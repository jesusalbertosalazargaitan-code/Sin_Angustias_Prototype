using UnityEngine;
using UnityEngine.InputSystem;
using Cinemachine;
using UnityEngine.SceneManagement;
using System.Collections;
using System.Collections.Generic;

[DefaultExecutionOrder(100)]
public class CameraController : MonoBehaviour
{
    [Header("Referencias Existentes")]
    public PlayerController playerController;
    public Transform player;
    public float sensibylity = 15f;
    public Transform flashlightTransform;
    public Transform armBone;
    public GameObject stamina;

    [Header("Cinemachine First-Person")]
    public CinemachineVirtualCamera virtualCamera;
    public float baseFOV = 70f;
    public float sprintFOV = 75f;
    public float fovSmoothSpeed = 8f;

    private CinemachineBrain brain;
    private CinemachinePOV pov;
    private CinemachineInputProvider inputProvider;
    private Transform cameraRoot;
    private Quaternion armPreLateLocalRot;
    private bool hasArmPreLateRot = false;
    private readonly RaycastHit[] aimHits = new RaycastHit[12];
    public bool activeCam = false;

    void Start()
    {
        StartCoroutine(WaitsecondsCam());

        if (playerController == null)
        {
            GameObject pObj = GameObject.FindGameObjectWithTag("Player");
            if (pObj == null) pObj = GameObject.Find("Player");
            if (pObj != null) playerController = pObj.GetComponent<PlayerController>();
        }
        if (player == null)
        {
            if (playerController != null)
                player = playerController.transform;
            else
                player = GameObject.FindGameObjectWithTag("Player")?.transform;
        }

        if (player != null)
        {
            cameraRoot = player.Find("CameraRoot");
            if (armBone == null)
                armBone = FindChildRecursive(player, "RightArm");
            if (armBone != null && (playerController == null || playerController.hasFlashlight))
            {
                armPreLateLocalRot = armBone.localRotation;
                hasArmPreLateRot = true;
            }
            if (flashlightTransform != null && flashlightTransform.GetComponent<Light>() == null)
            {
                Light[] nestedLights = flashlightTransform.GetComponentsInChildren<Light>(true);
                for (int i = 0; i < nestedLights.Length; i++)
                {
                    if (nestedLights[i] != null && nestedLights[i].type == LightType.Spot)
                    {
                        flashlightTransform = nestedLights[i].transform;
                        break;
                    }
                }
            }
            if (flashlightTransform == null)
            {
                Light[] lights = player.GetComponentsInChildren<Light>(true);
                for (int i = 0; i < lights.Length; i++)
                {
                    Light l = lights[i];
                    if (l == null || l.type != LightType.Spot) continue;
                    if (l.transform != transform && !l.transform.IsChildOf(transform))
                    {
                        flashlightTransform = l.transform;
                        break;
                    }
                }
            }
        }

        brain = GetComponent<CinemachineBrain>();
        if (virtualCamera == null) virtualCamera = FindFirstObjectByType<CinemachineVirtualCamera>();

        if (virtualCamera != null)
        {
            pov = virtualCamera.GetCinemachineComponent<CinemachinePOV>();
            inputProvider = virtualCamera.GetComponent<CinemachineInputProvider>();

            if (pov != null)
            {
                // Límites anatómicos naturales del cuello humano
                pov.m_VerticalAxis.m_MinValue = -60f;
                pov.m_VerticalAxis.m_MaxValue = 65f;
                pov.m_VerticalAxis.m_Wrap = false;
                pov.m_HorizontalAxis.m_MinValue = -180f;
                pov.m_HorizontalAxis.m_MaxValue = 180f;
                pov.m_HorizontalAxis.m_Wrap = true;

                if (player != null)
                    pov.m_HorizontalAxis.Value = player.eulerAngles.y;

                // Calibra velocidad para <Mouse>/delta (píxeles/frame)
                float gain = Mathf.Max(0.05f, sensibylity * 0.015f);
                pov.m_VerticalAxis.m_SpeedMode = AxisState.SpeedMode.InputValueGain;
                pov.m_HorizontalAxis.m_SpeedMode = AxisState.SpeedMode.InputValueGain;
                pov.m_VerticalAxis.m_MaxSpeed = gain;
                pov.m_HorizontalAxis.m_MaxSpeed = gain;
            }
        }

        Cursor.lockState = CursorLockMode.Locked;
        Cursor.visible = false;
    }

    // Mantiene compatibilidad con UnityEvents antiguos de PlayerInput sin duplicar rotación
    public void OnCamera(InputValue value) { }

    void Update()
    {
        if (armBone != null && hasArmPreLateRot)
        {
            armBone.localRotation = armPreLateLocalRot;
            hasArmPreLateRot = false;
        }

        bool isDead = playerController != null && playerController.GameOver;
        bool isPaused = Time.timeScale == 0f;

        if (isDead && activeCam == true)
        {
            // Desactiva CinemachineBrain para que el Animator ejecute la animación de muerte sobre Main Camera
            if (brain != null && brain.enabled && activeCam == true) brain.enabled = false;
            if (inputProvider != null && inputProvider.enabled && activeCam == true) inputProvider.enabled = false;
            Cursor.lockState = CursorLockMode.None;
            Cursor.visible = true;
            return;
        }

        if (isPaused)
        {
            if (inputProvider != null && inputProvider.enabled && activeCam == true) inputProvider.enabled = false;
            return;
        }

        if (brain != null && !brain.enabled && activeCam == true) brain.enabled = true;
        if (inputProvider != null && !inputProvider.enabled && activeCam == true) inputProvider.enabled = true;

        // FOV Dinámico en la Virtual Camera
        if (virtualCamera != null && playerController != null && activeCam == true)
        {
            bool isSprinting = playerController.IsSprinting;
            float targetFOV = isSprinting ? sprintFOV : baseFOV;
            virtualCamera.m_Lens.FieldOfView = Mathf.Lerp(virtualCamera.m_Lens.FieldOfView, targetFOV, Time.deltaTime * fovSmoothSpeed);
        }
    }

    void LateUpdate()
    {
        if (playerController != null && playerController.GameOver) return;

        float yaw = (pov != null) ? pov.m_HorizontalAxis.Value : transform.eulerAngles.y;
        float pitch = (pov != null) ? pov.m_VerticalAxis.Value : transform.localEulerAngles.x;
        if (pitch > 180f && activeCam == true) pitch -= 360f;

        // 1. Alinea horizontalmente el cuerpo 1:1 con la mirada para girar todo el cuerpo y nunca ver la espalda
        if (player != null && activeCam == true)
        {
            player.rotation = Quaternion.Euler(0f, yaw, 0f);
        }

        // Mantiene la posición exacta en los ojos (CameraRoot) y evita doble rotación heredada por ser hija de Player
        if (cameraRoot != null && activeCam == true)
        {
            transform.position = cameraRoot.position;
        }
        transform.rotation = Quaternion.Euler(pitch, yaw, 0f);

        bool useFlashlightPose = (playerController == null || playerController.hasFlashlight);

        // 2. Inclina el brazo derecho suavemente en el plano vertical sin acumular rotación entre frames
        if (useFlashlightPose && armBone != null && player != null && activeCam == true)
        {
            armPreLateLocalRot = armBone.localRotation;
            hasArmPreLateRot = true;
            float clampedPitch = Mathf.Clamp(pitch, -60f, 65f);
            armBone.Rotate(player.right, clampedPitch * 0.6f, Space.World);
        }

        // 3. Garantiza que la linterna apunte exactamente a donde mira la cámara
        if (useFlashlightPose && flashlightTransform != null && flashlightTransform != transform && activeCam == true)
        {
            AimFlashlightAtCameraGaze();
        }
    }

    private void AimFlashlightAtCameraGaze()
    {
        Ray ray = new Ray(transform.position, transform.forward);
        Vector3 targetPoint = ray.GetPoint(50f);

        int hitCount = Physics.RaycastNonAlloc(ray, aimHits, 50f, ~0, QueryTriggerInteraction.Ignore);
        float closestDist = float.MaxValue;
        for (int i = 0; i < hitCount; i++)
        {
            RaycastHit hit = aimHits[i];
            if (hit.collider == null) continue;
            if (player != null && (hit.collider.transform == player || hit.collider.transform.IsChildOf(player)))
                continue;
            if (hit.distance < 0.75f)
                continue;
            if (hit.distance < closestDist)
            {
                closestDist = hit.distance;
                targetPoint = hit.point;
            }
        }

        flashlightTransform.LookAt(targetPoint, transform.up);
    }

    private Transform FindChildRecursive(Transform parent, string name)
    {
        foreach (Transform child in parent.GetComponentsInChildren<Transform>(true))
        {
            if (child.name.Contains(name))
                return child;
        }
        return null;
    }
    IEnumerator WaitsecondsCam()
    {
        yield return new WaitForSeconds(4f);
        if (stamina != null) stamina.SetActive(true);
        activeCam = true;
    }
}
