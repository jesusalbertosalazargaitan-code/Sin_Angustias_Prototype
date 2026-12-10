using UnityEngine;

public class SuspenseAudioController : MonoBehaviour
{
    public static SuspenseAudioController Instance { get; private set; }

    [Header("Configuración de Audio de Suspenso (Solo Lvl 2)")]
    public AudioSource suspenseSource;
    public AudioClip suspenseClip;
    public AudioClip[] scaryClips;

    [Header("Tiempos e Intervalos (segundos)")]
    public float minCooldown = 28f;
    public float minRandomInterval = 30f;
    public float maxRandomInterval = 45f;
    [Range(0f, 1f)]
    public float volume = 0.85f;

    private float lastPlayTime = -999f;
    private float nextRandomPulseTime;
    private AudioClip lastPlayedClip;

    private void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(this);
            return;
        }
        Instance = this;
    }

    private void Start()
    {
        nextRandomPulseTime = Time.time + Random.Range(minRandomInterval, maxRandomInterval);
    }

    private void OnDestroy()
    {
        if (Instance == this)
        {
            Instance = null;
        }
    }

    private void Update()
    {
        if (Time.timeScale <= 0f)
            return;

        if (Time.time >= nextRandomPulseTime)
        {
            TryPlaySuspense();
            if (Time.time >= nextRandomPulseTime)
            {
                nextRandomPulseTime = Time.time + Random.Range(minRandomInterval, maxRandomInterval);
            }
        }
    }

    public void TryPlaySuspense()
    {
        if (Time.timeScale <= 0f)
            return;

        if (Time.time - lastPlayTime < minCooldown)
            return;

        if (suspenseSource == null || suspenseSource.isPlaying)
            return;

        AudioClip chosen = SelectScaryClip();
        if (chosen == null)
            return;

        lastPlayTime = Time.time;
        nextRandomPulseTime = Time.time + Random.Range(minRandomInterval, maxRandomInterval);
        lastPlayedClip = chosen;
        suspenseSource.PlayOneShot(chosen, volume);
    }

    private AudioClip SelectScaryClip()
    {
        if (scaryClips != null && scaryClips.Length > 0)
        {
            int validCount = 0;
            for (int i = 0; i < scaryClips.Length; i++)
            {
                if (scaryClips[i] != null) validCount++;
            }

            if (validCount > 0)
            {
                AudioClip[] valid = new AudioClip[validCount];
                int idx = 0;
                for (int i = 0; i < scaryClips.Length; i++)
                {
                    if (scaryClips[i] != null) valid[idx++] = scaryClips[i];
                }

                if (valid.Length == 1)
                {
                    return valid[0];
                }

                for (int attempt = 0; attempt < 6; attempt++)
                {
                    AudioClip candidate = valid[Random.Range(0, valid.Length)];
                    if (candidate != lastPlayedClip)
                    {
                        return candidate;
                    }
                }
                return valid[0] != lastPlayedClip ? valid[0] : valid[1];
            }
        }

        return suspenseClip;
    }
}
