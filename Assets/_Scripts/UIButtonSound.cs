using UnityEngine;
using UnityEngine.UI;

[RequireComponent(typeof(Button))]
public class UIButtonSound : MonoBehaviour
{
    public AudioClip clickClip;
    [Range(0f, 1f)] public float volumeScale = 1f;

    private static AudioSource sharedSource;
    private static bool isQuitting = false;
    private Button cachedButton;

    private void Awake()
    {
        cachedButton = GetComponent<Button>();
        if (cachedButton != null)
        {
            cachedButton.onClick.RemoveListener(PlayClickSound);
            cachedButton.onClick.AddListener(PlayClickSound);
        }
    }

    private void OnDestroy()
    {
        if (cachedButton != null)
        {
            cachedButton.onClick.RemoveListener(PlayClickSound);
        }
    }

    private void OnApplicationQuit()
    {
        isQuitting = true;
    }

    public void PlayClickSound()
    {
        if (clickClip == null || isQuitting) return;
        AudioSource src = GetOrCreateSharedSource();
        if (src == null) return;
        src.volume = 1f;
        src.PlayOneShot(clickClip, Mathf.Clamp01(volumeScale) * GameManager.CurrentSFXVolume);
    }

    private static AudioSource GetOrCreateSharedSource()
    {
        if (sharedSource != null) return sharedSource;
        GameObject existing = GameObject.Find("UIButtonSoundPlayer");
        if (existing != null)
        {
            sharedSource = existing.GetComponent<AudioSource>();
            if (sharedSource != null) return sharedSource;
        }

        GameObject go = new GameObject("UIButtonSoundPlayer");
        DontDestroyOnLoad(go);
        sharedSource = go.AddComponent<AudioSource>();
        sharedSource.playOnAwake = false;
        sharedSource.loop = false;
        sharedSource.spatialBlend = 0f;
        sharedSource.ignoreListenerPause = true;
        sharedSource.volume = 1f;
        return sharedSource;
    }
}
