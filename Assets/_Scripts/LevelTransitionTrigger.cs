using Cinemachine;
using UnityEngine;
using UnityEngine.AI;
using UnityEngine.InputSystem;
using UnityEngine.SceneManagement;
using UnityEngine.UI;
using UnityEngine.Video;

public class LevelTransitionTrigger : MonoBehaviour
{
    [Header("Scene Transition")]
    public string targetSceneName = "Lvl 2";
    public int targetBuildIndex = 0;

    [Header("EndGame Video (Opcional - Lvl 2)")]
    public VideoClip endGameVideoClip;
    public float fadeToWhiteDuration = 1.2f;
    public float fadeInVideoDuration = 0.8f;
    public float fadeOutEndDuration = 1.0f;
    public bool allowSkip = true;

    private bool transitioning = false;
    private bool isPlayingEndVideo = false;
    private bool isFinishingEndVideo = false;

    private GameObject endVideoCanvasGO;
    private RawImage endVideoRawImage;
    private VideoPlayer endVideoPlayer;
    private AudioSource endVideoAudioSource;
    private RenderTexture runtimeRT;

    private void Update()
    {
        if (!isPlayingEndVideo || isFinishingEndVideo || !allowSkip) return;

        bool skipPressed = Input.GetKeyDown(KeyCode.Escape) || Input.GetKeyDown(KeyCode.Space);
        if (!skipPressed && Keyboard.current != null)
        {
            skipPressed = Keyboard.current.escapeKey.wasPressedThisFrame || Keyboard.current.spaceKey.wasPressedThisFrame;
        }

        if (skipPressed)
        {
            FinishEndGameSequence();
        }
    }

    private void OnTriggerEnter(Collider other)
    {
        if (transitioning) return;

        if (other.CompareTag("Player") || other.GetComponentInParent<PlayerController>() != null)
        {
            transitioning = true;
            Debug.Log($"[LevelTransitionTrigger] Player entered level transition trigger. Loading '{targetSceneName}'...");

            if (endGameVideoClip != null)
            {
                FreezeGameplayAndMuteAmbience(other.gameObject);
                if (ScreenFader.Instance != null)
                {
                    ScreenFader.Instance.FadeOutToWhite(fadeToWhiteDuration, BeginEndGameVideo);
                }
                else
                {
                    BeginEndGameVideo();
                }
                return;
            }

            if (targetSceneName == "MainMenú" || targetSceneName == "0")
            {
                Time.timeScale = 1f;
                Cursor.lockState = CursorLockMode.None;
                Cursor.visible = true;
            }

            DynamicGI.UpdateEnvironment();
            SceneManager.LoadScene(targetSceneName);
        }
    }

    private void FreezeGameplayAndMuteAmbience(GameObject playerObj)
    {
        PlayerController pc = playerObj.GetComponent<PlayerController>();
        if (pc == null) pc = playerObj.GetComponentInParent<PlayerController>();
        if (pc != null)
        {
            pc.safeZone = true;
            if (pc.footstepSource != null && pc.footstepSource.isPlaying) pc.footstepSource.Stop();
            if (pc.breathSource != null && pc.breathSource.isPlaying) pc.breathSource.Stop();
            pc.enabled = false;
        }

        Rigidbody rb = playerObj.GetComponent<Rigidbody>();
        if (rb == null) rb = playerObj.GetComponentInParent<Rigidbody>();
        if (rb != null)
        {
            rb.velocity = Vector3.zero;
            rb.angularVelocity = Vector3.zero;
            rb.isKinematic = true;
        }

        Camera mainCam = Camera.main;
        CameraController camCtrl = mainCam != null ? mainCam.GetComponent<CameraController>() : FindFirstObjectByType<CameraController>();
        if (camCtrl != null)
        {
            camCtrl.enabled = false;
        }

        CinemachineInputProvider[] inputProviders = FindObjectsOfType<CinemachineInputProvider>(true);
        for (int i = 0; i < inputProviders.Length; i++)
        {
            if (inputProviders[i] != null) inputProviders[i].enabled = false;
        }

        EnemyIA[] enemies = FindObjectsOfType<EnemyIA>(true);
        for (int i = 0; i < enemies.Length; i++)
        {
            EnemyIA ia = enemies[i];
            if (ia == null) continue;
            NavMeshAgent agent = ia.GetComponent<NavMeshAgent>();
            if (agent != null && agent.enabled)
            {
                if (agent.isOnNavMesh)
                {
                    agent.isStopped = true;
                    agent.ResetPath();
                }
                agent.enabled = false;
            }
            ia.enabled = false;
        }

        SuspenseAudioController susp = FindFirstObjectByType<SuspenseAudioController>();
        if (susp != null)
        {
            if (susp.suspenseSource != null && susp.suspenseSource.isPlaying) susp.suspenseSource.Stop();
            susp.enabled = false;
        }

        GameManager gm = FindFirstObjectByType<GameManager>();
        if (gm != null)
        {
            gm.menuOff = true;
            if (gm.pause != null) gm.pause.SetActive(false);
            if (gm.options != null) gm.options.SetActive(false);
        }

        AudioSource[] allSources = FindObjectsOfType<AudioSource>(true);
        for (int i = 0; i < allSources.Length; i++)
        {
            AudioSource src = allSources[i];
            if (src == null) continue;
            if (GameManager.IsMusicAudioSource(src) || src.loop)
            {
                src.Stop();
            }
        }
    }

    private void BeginEndGameVideo()
    {
        if (endGameVideoClip == null)
        {
            FinishEndGameSequence();
            return;
        }

        endVideoCanvasGO = new GameObject("EndGameVideoCanvas", typeof(RectTransform), typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster));
        Canvas c = endVideoCanvasGO.GetComponent<Canvas>();
        c.renderMode = RenderMode.ScreenSpaceOverlay;
        c.sortingOrder = 600;

        CanvasScaler cs = endVideoCanvasGO.GetComponent<CanvasScaler>();
        cs.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
        cs.referenceResolution = new Vector2(1920f, 1080f);

        GameObject bgGO = new GameObject("BlackBackdrop", typeof(RectTransform), typeof(Image));
        bgGO.transform.SetParent(endVideoCanvasGO.transform, false);
        RectTransform bgRT = bgGO.GetComponent<RectTransform>();
        bgRT.anchorMin = Vector2.zero;
        bgRT.anchorMax = Vector2.one;
        bgRT.offsetMin = Vector2.zero;
        bgRT.offsetMax = Vector2.zero;
        Image bgImg = bgGO.GetComponent<Image>();
        bgImg.color = Color.black;

        GameObject rawGO = new GameObject("EndGameVideoDisplay", typeof(RectTransform), typeof(RawImage));
        rawGO.transform.SetParent(endVideoCanvasGO.transform, false);
        RectTransform rawRT = rawGO.GetComponent<RectTransform>();
        rawRT.anchorMin = Vector2.zero;
        rawRT.anchorMax = Vector2.one;
        rawRT.offsetMin = Vector2.zero;
        rawRT.offsetMax = Vector2.zero;
        endVideoRawImage = rawGO.GetComponent<RawImage>();
        endVideoRawImage.color = Color.black;

        int w = endGameVideoClip.width > 0 ? (int)endGameVideoClip.width : 1280;
        int h = endGameVideoClip.height > 0 ? (int)endGameVideoClip.height : 720;
        runtimeRT = new RenderTexture(w, h, 0, RenderTextureFormat.ARGB32);
        runtimeRT.Create();

        endVideoAudioSource = endVideoCanvasGO.AddComponent<AudioSource>();
        endVideoAudioSource.playOnAwake = false;
        endVideoAudioSource.loop = false;
        endVideoAudioSource.spatialBlend = 0f;
        endVideoAudioSource.volume = GameManager.CurrentMusicVolume;

        endVideoPlayer = endVideoCanvasGO.AddComponent<VideoPlayer>();
        endVideoPlayer.source = VideoSource.VideoClip;
        endVideoPlayer.clip = endGameVideoClip;
        endVideoPlayer.playOnAwake = false;
        endVideoPlayer.isLooping = false;
        endVideoPlayer.waitForFirstFrame = true;
        endVideoPlayer.aspectRatio = VideoAspectRatio.FitInside;
        endVideoPlayer.renderMode = VideoRenderMode.RenderTexture;
        endVideoPlayer.targetTexture = runtimeRT;
        endVideoPlayer.audioOutputMode = VideoAudioOutputMode.AudioSource;
        endVideoPlayer.EnableAudioTrack(0, true);
        endVideoPlayer.SetTargetAudioSource(0, endVideoAudioSource);

        endVideoRawImage.texture = runtimeRT;

        endVideoPlayer.prepareCompleted += OnEndVideoPrepared;
        endVideoPlayer.loopPointReached += OnEndVideoFinished;
        endVideoPlayer.errorReceived += OnEndVideoError;
        endVideoPlayer.Prepare();
    }

    private void OnEndVideoPrepared(VideoPlayer vp)
    {
        if (isFinishingEndVideo) return;
        isPlayingEndVideo = true;
        if (endVideoRawImage != null) endVideoRawImage.color = Color.white;
        vp.Play();
        if (ScreenFader.Instance != null)
        {
            ScreenFader.Instance.FadeInFromWhite(fadeInVideoDuration);
        }
    }

    private void OnEndVideoFinished(VideoPlayer vp)
    {
        FinishEndGameSequence();
    }

    private void OnEndVideoError(VideoPlayer vp, string msg)
    {
        Debug.LogError("[LevelTransitionTrigger] EndGame video error: " + msg);
        FinishEndGameSequence();
    }

    private void FinishEndGameSequence()
    {
        if (isFinishingEndVideo) return;
        isFinishingEndVideo = true;
        isPlayingEndVideo = false;

        if (endVideoPlayer != null)
        {
            endVideoPlayer.prepareCompleted -= OnEndVideoPrepared;
            endVideoPlayer.loopPointReached -= OnEndVideoFinished;
            endVideoPlayer.errorReceived -= OnEndVideoError;
            if (endVideoPlayer.isPlaying) endVideoPlayer.Stop();
        }

        Time.timeScale = 1f;
        Cursor.lockState = CursorLockMode.None;
        Cursor.visible = true;

        if (ScreenFader.Instance != null)
        {
            ScreenFader.Instance.FadeOutAndLoadScene(targetBuildIndex, fadeOutEndDuration);
        }
        else
        {
            DynamicGI.UpdateEnvironment();
            SceneManager.LoadScene(targetBuildIndex);
        }
    }

    private void OnDestroy()
    {
        if (endVideoPlayer != null)
        {
            endVideoPlayer.prepareCompleted -= OnEndVideoPrepared;
            endVideoPlayer.loopPointReached -= OnEndVideoFinished;
            endVideoPlayer.errorReceived -= OnEndVideoError;
            if (endVideoPlayer.targetTexture == runtimeRT)
            {
                endVideoPlayer.targetTexture = null;
            }
        }

        if (runtimeRT != null)
        {
            runtimeRT.Release();
            Destroy(runtimeRT);
            runtimeRT = null;
        }
    }
}
