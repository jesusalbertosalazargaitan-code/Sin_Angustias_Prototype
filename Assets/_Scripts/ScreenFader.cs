using System;
using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

public class ScreenFader : MonoBehaviour
{
    private static ScreenFader instance;
    private static bool applicationIsQuitting = false;

    public static ScreenFader Instance
    {
        get
        {
            if (applicationIsQuitting) return null;
            if (instance == null)
            {
                instance = FindFirstObjectByType<ScreenFader>();
                if (instance == null)
                {
                    GameObject go = new GameObject("ScreenFader");
                    instance = go.AddComponent<ScreenFader>();
                }
            }
            return instance;
        }
    }

    private Canvas faderCanvas;
    private CanvasGroup canvasGroup;
    private Image blackImage;
    private Coroutine activeFadeCoroutine;
    private bool isLoadingScene = false;
    private bool shouldFadeInOnSceneLoaded = false;
    private float pendingFadeInDuration = 1.0f;

    private void Awake()
    {
        if (instance != null && instance != this)
        {
            Destroy(gameObject);
            return;
        }

        instance = this;
        transform.SetParent(null);
        DontDestroyOnLoad(gameObject);
        EnsureOverlayUI();
    }

    private void OnEnable()
    {
        SceneManager.sceneLoaded -= OnSceneLoaded;
        SceneManager.sceneLoaded += OnSceneLoaded;
    }

    private void OnDisable()
    {
        SceneManager.sceneLoaded -= OnSceneLoaded;
    }

    private void OnDestroy()
    {
        SceneManager.sceneLoaded -= OnSceneLoaded;
        if (instance == this)
        {
            instance = null;
        }
    }

    private void OnApplicationQuit()
    {
        applicationIsQuitting = true;
    }

    private void EnsureOverlayUI()
    {
        if (faderCanvas == null)
        {
            faderCanvas = GetComponent<Canvas>();
            if (faderCanvas == null)
            {
                faderCanvas = gameObject.AddComponent<Canvas>();
            }
            faderCanvas.renderMode = RenderMode.ScreenSpaceOverlay;
            faderCanvas.sortingOrder = 999;

            CanvasScaler scaler = GetComponent<CanvasScaler>();
            if (scaler == null)
            {
                scaler = gameObject.AddComponent<CanvasScaler>();
            }
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(1920f, 1080f);

            if (GetComponent<GraphicRaycaster>() == null)
            {
                gameObject.AddComponent<GraphicRaycaster>();
            }
        }

        Transform existingOverlay = transform.Find("BlackOverlay");
        GameObject overlayGO = existingOverlay != null ? existingOverlay.gameObject : null;
        if (overlayGO == null)
        {
            overlayGO = new GameObject("BlackOverlay", typeof(RectTransform), typeof(Image), typeof(CanvasGroup));
            overlayGO.transform.SetParent(transform, false);
        }

        RectTransform rt = overlayGO.GetComponent<RectTransform>();
        rt.anchorMin = Vector2.zero;
        rt.anchorMax = Vector2.one;
        rt.offsetMin = Vector2.zero;
        rt.offsetMax = Vector2.zero;

        blackImage = overlayGO.GetComponent<Image>();
        if (blackImage == null) blackImage = overlayGO.AddComponent<Image>();
        blackImage.color = Color.black;
        blackImage.raycastTarget = true;

        canvasGroup = overlayGO.GetComponent<CanvasGroup>();
        if (canvasGroup == null) canvasGroup = overlayGO.AddComponent<CanvasGroup>();
        canvasGroup.alpha = 0f;
        canvasGroup.blocksRaycasts = false;
        canvasGroup.interactable = false;
    }

    public void SetBlackInstant()
    {
        EnsureOverlayUI();
        StopActiveFade();
        if (blackImage != null) blackImage.color = Color.black;
        canvasGroup.alpha = 1f;
        canvasGroup.blocksRaycasts = true;
    }

    public void FadeInFromBlack(float duration = 1.0f)
    {
        EnsureOverlayUI();
        StopActiveFade();
        if (blackImage != null) blackImage.color = Color.black;
        canvasGroup.alpha = 1f;
        canvasGroup.blocksRaycasts = true;
        activeFadeCoroutine = StartCoroutine(FadeRoutine(1f, 0f, duration, false, null));
    }

    public void FadeOutToBlack(float duration = 1.0f, Action onComplete = null)
    {
        EnsureOverlayUI();
        StopActiveFade();
        if (blackImage != null) blackImage.color = Color.black;
        canvasGroup.blocksRaycasts = true;
        activeFadeCoroutine = StartCoroutine(FadeRoutine(canvasGroup.alpha, 1f, duration, true, onComplete));
    }

    public void FadeOutToWhite(float duration = 1.2f, Action onComplete = null)
    {
        EnsureOverlayUI();
        StopActiveFade();
        if (blackImage != null) blackImage.color = Color.white;
        canvasGroup.blocksRaycasts = true;
        activeFadeCoroutine = StartCoroutine(FadeRoutine(canvasGroup.alpha, 1f, duration, true, onComplete));
    }

    public void FadeInFromWhite(float duration = 0.8f)
    {
        EnsureOverlayUI();
        StopActiveFade();
        if (blackImage != null) blackImage.color = Color.white;
        canvasGroup.alpha = 1f;
        canvasGroup.blocksRaycasts = true;
        activeFadeCoroutine = StartCoroutine(FadeRoutine(1f, 0f, duration, false, () =>
        {
            if (blackImage != null) blackImage.color = Color.black;
        }));
    }

    public void FadeOutAndLoadScene(string sceneName, float duration = 1.0f)
    {
        if (isLoadingScene || string.IsNullOrEmpty(sceneName)) return;
        isLoadingScene = true;
        Time.timeScale = 1f;
        shouldFadeInOnSceneLoaded = true;
        pendingFadeInDuration = Mathf.Max(0.05f, duration);

        FadeOutToBlack(duration, () =>
        {
            DynamicGI.UpdateEnvironment();
            SceneManager.LoadScene(sceneName);
        });
    }

    public void FadeOutAndLoadScene(int buildIndex, float duration = 1.0f)
    {
        if (isLoadingScene) return;
        isLoadingScene = true;
        Time.timeScale = 1f;
        shouldFadeInOnSceneLoaded = true;
        pendingFadeInDuration = Mathf.Max(0.05f, duration);

        FadeOutToBlack(duration, () =>
        {
            DynamicGI.UpdateEnvironment();
            SceneManager.LoadScene(buildIndex);
        });
    }

    private void OnSceneLoaded(Scene scene, LoadSceneMode mode)
    {
        isLoadingScene = false;
        if (shouldFadeInOnSceneLoaded)
        {
            shouldFadeInOnSceneLoaded = false;
            FadeInFromBlack(pendingFadeInDuration);
        }
    }

    private void StopActiveFade()
    {
        if (activeFadeCoroutine != null)
        {
            StopCoroutine(activeFadeCoroutine);
            activeFadeCoroutine = null;
        }
    }

    private IEnumerator FadeRoutine(float fromAlpha, float toAlpha, float duration, bool blockAtEnd, Action onComplete)
    {
        if (duration <= 0f)
        {
            canvasGroup.alpha = toAlpha;
            canvasGroup.blocksRaycasts = blockAtEnd && toAlpha > 0f;
            activeFadeCoroutine = null;
            onComplete?.Invoke();
            yield break;
        }

        float elapsed = 0f;
        while (elapsed < duration)
        {
            elapsed += Time.unscaledDeltaTime;
            float t = Mathf.Clamp01(elapsed / duration);
            canvasGroup.alpha = Mathf.Lerp(fromAlpha, toAlpha, t);
            yield return null;
        }

        canvasGroup.alpha = toAlpha;
        canvasGroup.blocksRaycasts = blockAtEnd && toAlpha > 0f;
        activeFadeCoroutine = null;
        onComplete?.Invoke();
    }
}
