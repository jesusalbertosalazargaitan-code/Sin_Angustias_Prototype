using System;
using UnityEngine;

public class PlayerStamina : MonoBehaviour
{
    [Header("Configuración de Estamina")]
    public float maxStamina = 100f;
    public float currentStamina = 100f;
    public float drainRate = 25f;
    public float regenRate = 18f;
    public float exhaustedRegenRate = 12f;
    public float exhaustionCooldown = 2.5f;
    public float minSprintThreshold = 25f;

    [Header("Mejoras por Reliquias")]
    // [0] = 1ra reliquia, [1] = 2da reliquia, [2] = 3ra reliquia
    public float[] maxStaminaTiers = { 125f, 160f, 200f };
    public float[] regenRateTiers = { 22f, 27f, 35f };
    public float[] exhaustedRegenTiers = { 15f, 19f, 25f };

    private int relicsCollectedCount = 0;

    [Header("Referencias")]
    public PlayerController playerController;

    private bool wantsToSprint = false;
    private float cooldownTimer = 0f;

    public bool IsExhausted { get; private set; }
    public bool CanSprint => !IsExhausted && currentStamina > 0.1f;
    public float NormalizedStamina => maxStamina > 0f ? Mathf.Clamp01(currentStamina / maxStamina) : 0f;

    public event Action<float, bool> OnStaminaUpdated;

    private void Awake()
    {
        if (playerController == null)
        {
            playerController = GetComponent<PlayerController>();
        }
        currentStamina = Mathf.Clamp(currentStamina, 0f, maxStamina);
    }

    private void Start()
    {
        OnStaminaUpdated?.Invoke(NormalizedStamina, IsExhausted);
    }

    public void UpgradeStaminaFromRelic()
    {
        // Aplicamos cada mejora verificando el límite de cada arreglo por seguridad
        if (relicsCollectedCount < maxStaminaTiers.Length)
        {
            maxStamina = maxStaminaTiers[relicsCollectedCount];
        }

        if (relicsCollectedCount < regenRateTiers.Length)
        {
            regenRate = regenRateTiers[relicsCollectedCount];
        }

        if (relicsCollectedCount < exhaustedRegenTiers.Length)
        {
            exhaustedRegenRate = exhaustedRegenTiers[relicsCollectedCount];
        }

        // Rellenamos la estamina actual y quitamos el estado de agotamiento como recompensa
        currentStamina = maxStamina;
        IsExhausted = false;
        cooldownTimer = 0f;

        relicsCollectedCount++;

        OnStaminaUpdated?.Invoke(NormalizedStamina, IsExhausted);

        Debug.Log($"[PlayerStamina] Nivel {relicsCollectedCount} alcanzado. Max: {maxStamina} | Regen: {regenRate} | Exhausted Regen: {exhaustedRegenRate}");
    }

    public void SetSprintIntent(bool intent)
    {
        wantsToSprint = intent;
    }

    private void Update()
    {
        if (Time.timeScale <= 0f) return;
        if (playerController != null && (!playerController.enabled || playerController.GameOver)) return;

        if (wantsToSprint && CanSprint)
        {
            currentStamina -= drainRate * Time.deltaTime;
            if (currentStamina <= 0f)
            {
                currentStamina = 0f;
                IsExhausted = true;
                cooldownTimer = exhaustionCooldown;
            }
        }
        else
        {
            if (IsExhausted)
            {
                if (cooldownTimer > 0f)
                {
                    cooldownTimer -= Time.deltaTime;
                }
                currentStamina = Mathf.Min(maxStamina, currentStamina + exhaustedRegenRate * Time.deltaTime);

                if (cooldownTimer <= 0f && currentStamina >= minSprintThreshold)
                {
                    IsExhausted = false;
                    cooldownTimer = 0f;
                }
            }
            else
            {
                if (currentStamina < maxStamina)
                {
                    currentStamina = Mathf.Min(maxStamina, currentStamina + regenRate * Time.deltaTime);
                }
            }
        }

        OnStaminaUpdated?.Invoke(NormalizedStamina, IsExhausted);
    }
}
