using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.UI;
using UnityEngine.Video;

public class IntroVideoController : MonoBehaviour
{
    [Header("Video")]
    public VideoPlayer videoPlayer;
    public VideoClip videoClip;
    public RawImage videoRawImage;
    public GameObject videoCanvasRoot;

    [Header("Audio")]
    public AudioClip narratorClip;
    public AudioSource voiceSource;
    public AudioSource videoAudioSource;
    public AudioSource menuAmbientSource;

    [Header("Menu Canvases")]
    public GameObject mainMenuCanvas;
    public GameObject optionsCanvas;

    [Header("Transition")]
    public float menuFadeInDuration = 1.0f;
    public bool allowSkip = true;
    public bool allowNarratorToFinishOverMenu = true;

    private RenderTexture runtimeRenderTexture;
    private bool hasFinished = false;

    private void Awake()
    {
        if (menuAmbientSource != null)
        {
            menuAmbientSource.Stop();
        }

        if (mainMenuCanvas != null)
        {
            mainMenuCanvas.SetActive(false);
        }

        if (optionsCanvas != null)
        {
            optionsCanvas.SetActive(false);
        }

        if (videoCanvasRoot != null)
        {
            videoCanvasRoot.SetActive(true);
        }

        if (videoRawImage != null)
        {
            videoRawImage.color = Color.black;
        }
    }

    private void Start()
    {
        Time.timeScale = 1f;
        Cursor.lockState = CursorLockMode.None;
        Cursor.visible = true;

        if (videoPlayer == null)
        {
            videoPlayer = GetComponent<VideoPlayer>();
        }

        if (videoPlayer == null || (videoClip == null && videoPlayer.clip == null))
        {
            FinishIntro(true);
            return;
        }

        if (videoClip != null)
        {
            videoPlayer.source = VideoSource.VideoClip;
            videoPlayer.clip = videoClip;
        }

        int width = videoPlayer.clip != null && videoPlayer.clip.width > 0 ? (int)videoPlayer.clip.width : 1280;
        int height = videoPlayer.clip != null && videoPlayer.clip.height > 0 ? (int)videoPlayer.clip.height : 720;

        runtimeRenderTexture = new RenderTexture(width, height, 0, RenderTextureFormat.ARGB32);
        runtimeRenderTexture.Create();

        videoPlayer.renderMode = VideoRenderMode.RenderTexture;
        videoPlayer.targetTexture = runtimeRenderTexture;
        videoPlayer.playOnAwake = false;
        videoPlayer.isLooping = false;

        if (videoAudioSource != null)
        {
            videoPlayer.audioOutputMode = VideoAudioOutputMode.AudioSource;
            videoPlayer.EnableAudioTrack(0, true);
            videoPlayer.SetTargetAudioSource(0, videoAudioSource);
        }

        if (videoRawImage != null)
        {
            videoRawImage.texture = runtimeRenderTexture;
        }

        videoPlayer.prepareCompleted -= OnVideoPrepared;
        videoPlayer.prepareCompleted += OnVideoPrepared;
        videoPlayer.loopPointReached -= OnVideoFinished;
        videoPlayer.loopPointReached += OnVideoFinished;

        videoPlayer.Prepare();
    }

    private void Update()
    {
        if (!allowSkip || hasFinished) return;

        bool skipPressed = Input.GetKeyDown(KeyCode.Escape) || Input.GetKeyDown(KeyCode.Space);
        if (!skipPressed && Keyboard.current != null)
        {
            skipPressed = Keyboard.current.escapeKey.wasPressedThisFrame || Keyboard.current.spaceKey.wasPressedThisFrame;
        }

        if (skipPressed)
        {
            FinishIntro(true);
        }
    }

    private void OnVideoPrepared(VideoPlayer vp)
    {
        if (hasFinished) return;

        if (videoRawImage != null)
        {
            videoRawImage.color = Color.white;
        }

        vp.Play();

        if (voiceSource != null && narratorClip != null)
        {
            voiceSource.clip = narratorClip;
            voiceSource.loop = false;
            voiceSource.Play();
        }
    }

    private void OnVideoFinished(VideoPlayer vp)
    {
        FinishIntro(false);
    }

    public void FinishIntro(bool skipped)
    {
        if (hasFinished) return;
        hasFinished = true;

        if (videoPlayer != null)
        {
            videoPlayer.prepareCompleted -= OnVideoPrepared;
            videoPlayer.loopPointReached -= OnVideoFinished;
            if (videoPlayer.isPlaying)
            {
                videoPlayer.Stop();
            }
        }

        if (skipped || !allowNarratorToFinishOverMenu)
        {
            if (voiceSource != null && voiceSource.isPlaying)
            {
                voiceSource.Stop();
            }
        }

        if (ScreenFader.Instance != null)
        {
            ScreenFader.Instance.SetBlackInstant();
        }

        if (videoCanvasRoot != null)
        {
            videoCanvasRoot.SetActive(false);
        }

        if (optionsCanvas != null)
        {
            optionsCanvas.SetActive(false);
        }

        if (mainMenuCanvas != null)
        {
            mainMenuCanvas.SetActive(true);
        }

        Time.timeScale = 1f;
        Cursor.lockState = CursorLockMode.None;
        Cursor.visible = true;

        if (menuAmbientSource != null && !menuAmbientSource.isPlaying)
        {
            menuAmbientSource.Play();
        }

        if (ScreenFader.Instance != null)
        {
            ScreenFader.Instance.FadeInFromBlack(menuFadeInDuration);
        }
    }

    private void OnDestroy()
    {
        if (videoPlayer != null)
        {
            videoPlayer.prepareCompleted -= OnVideoPrepared;
            videoPlayer.loopPointReached -= OnVideoFinished;
            if (videoPlayer.targetTexture == runtimeRenderTexture)
            {
                videoPlayer.targetTexture = null;
            }
        }

        if (runtimeRenderTexture != null)
        {
            runtimeRenderTexture.Release();
            Destroy(runtimeRenderTexture);
            runtimeRenderTexture = null;
        }
    }
}
