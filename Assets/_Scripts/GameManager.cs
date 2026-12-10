using System.Collections;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

public class GameManager : MonoBehaviour
{
    public const string MUSIC_VOLUME_KEY = "MusicVolume";
    public const string SFX_VOLUME_KEY = "SFXVolume";

    public static float CurrentMusicVolume => Mathf.Clamp01(PlayerPrefs.GetFloat(MUSIC_VOLUME_KEY, 1.0f));
    public static float CurrentSFXVolume => Mathf.Clamp01(PlayerPrefs.GetFloat(SFX_VOLUME_KEY, 1.0f));

    [Header("Sliders de Audio (Opciones)")]
    public Slider musicSlider;
    public Slider sfxSlider;

    [Header("Audio Narrador (Lvl 1)")]
    public AudioSource narratorSource;
    private bool narratorWasPaused = false;

    private readonly Dictionary<AudioSource, float> baseAudioVolumes = new Dictionary<AudioSource, float>();

    [Header("Configuración de Ventana")]
    public int anchoVentana = 1270;
    public int altoVentana = 720;

    public int sceneChange; // Variable para cambiar la escena del juego desde el inspector
    public bool menuOff = false; // Variable para controlar el estado del menú de pausa
    public bool activeEnemy = true;
    public bool lvl1 = false;
    public GameObject pause; // Referencia al menú de pausa
    public GameObject options; // Referencia al menú de opciones 
    public GameObject menu; // Referencia al menú principal para desactivarlo al entrar en opciones
    public GameObject score; // Referencia al prefab del objeto que se recogerá para sumar puntos
    public GameObject enemy; // Referencia al prefab del enemigo para instanciarlo en la escena
    public GameObject end;
    public Vector3[] vectors3; // Array de posiciones para instanciar los objetos de puntuación
    public Light lightF; // Referencia a la luz que se encenderá y apagará con la tecla L
    public int objectScore; // Variable para llevar la cuenta de los objetos recogidos
    void Awake()
    {
        AudioListener.volume = 1.0f;
        ApplyAllAudioVolumes();
        DynamicGI.UpdateEnvironment();
    }

    void Start()
    {
        DynamicGI.UpdateEnvironment();
        if (narratorSource == null)
        {
            GameObject narratorObj = GameObject.Find("Audio_Narrador_Lvl1");
            if (narratorObj != null)
            {
                narratorSource = narratorObj.GetComponent<AudioSource>();
            }
        }
        ApplyAllAudioVolumes();

        if (options != null)
        {
            Slider[] sliders = options.GetComponentsInChildren<Slider>(true);
            for (int i = 0; i < sliders.Length; i++)
            {
                Slider s = sliders[i];
                if (s == null) continue;
                if (musicSlider == null && s.gameObject.name == "Slider_Musica")
                {
                    musicSlider = s;
                }
                else if (sfxSlider == null && s.gameObject.name == "Slider_Efectos")
                {
                    sfxSlider = s;
                }
            }
        }

        if (musicSlider != null)
        {
            musicSlider.SetValueWithoutNotify(CurrentMusicVolume);
            musicSlider.onValueChanged.RemoveListener(SetMusicVolume);
            musicSlider.onValueChanged.AddListener(SetMusicVolume);
        }

        if (sfxSlider != null)
        {
            sfxSlider.SetValueWithoutNotify(CurrentSFXVolume);
            sfxSlider.onValueChanged.RemoveListener(SetSFXVolume);
            sfxSlider.onValueChanged.AddListener(SetSFXVolume);
        }

        UpdateScore(0); // Inicializamos el contador de objetos recogidos a 0
        if (vectors3.Length >= 3) // Verificamos que hay al menos 6 posiciones disponibles para instanciar los objetos
        {
            InstansObjects(); // Llamamos al método para instanciar los objetos de puntuación en posiciones aleatorias
        }
    }

    // Update is called once per frame
    void Update()
    {
        if (Input.GetKeyDown(KeyCode.F11))
        {
            ScreenVision();
        }
        if (objectScore == 3 && activeEnemy == true)
        {
            Instantiate(enemy, new Vector3(84.32f, 0.675f, 68.73f), Quaternion.Euler(0, 0, 0)); // Instanciamos el prefab del enemigo en la posición del prefab con una rotación sin cambios
            end.SetActive(true);
            activeEnemy = false;
        }
        MenuPause(); // Llamamos al método para controlar el menú de pausa
    }
    public void UpdateScore(int add) // Método para actualizar el contador de objetos recogidos, se le pasa un valor que se suma al contador actual
    {
        objectScore += add; // Sumamos el valor pasado al contador de objetos recogidos
    }
    public void OnLight(InputValue value) // Método para controlar la luz con la tecla F, se llama automáticamente al presionar la tecla asignada en el Input System
    {
        if (lightF == null || !lightF.gameObject.activeInHierarchy) return;
        PlayerController pc = FindObjectOfType<PlayerController>();
        if (pc != null && !pc.hasFlashlight) return;
        if (value.isPressed) // Si la tecla está presionada, se cambia el estado de la luz (encendida o apagada)
            lightF.enabled = !lightF.enabled; // Cambiamos el estado de la luz utilizando el operador lógico NOT para alternar entre encendida y apagada
    }
    void InstansObjects()
    {

        List<Vector3> listaTemporal = new List<Vector3>(vectors3); // Creamos una lista temporal a partir del array de posiciones para poder barajarla


        for (int i = 0; i < listaTemporal.Count; i++) // Recorremos la lista temporal para barajarla utilizando el algoritmo de Fisher-Yates
        {
            Vector3 temp = listaTemporal[i]; // Guardamos el elemento actual en una variable temporal
            int randomIndex = Random.Range(i, listaTemporal.Count); // Generamos un índice aleatorio entre el índice actual y el final de la lista
            listaTemporal[i] = listaTemporal[randomIndex]; // Asignamos el elemento del índice aleatorio al índice actual
            listaTemporal[randomIndex] = temp; // Asignamos el elemento guardado en la variable temporal al índice aleatorio, completando el intercambio de elementos
        }

        for (int i = 0; i < 3; i++) // Recorremos las primeras 3 posiciones de la lista temporal (que ahora está barajada) para instanciar los objetos de puntuación en esas posiciones
        {
            Instantiate(score, listaTemporal[i], Quaternion.Euler(90, 0, 0)); // Instanciamos el prefab del objeto de puntuación en la posición correspondiente de la lista temporal, con una rotación de 90 grados en el eje X para que quede orientado hacia arriba
        }
    }
    public void MenuPause() //Metodo menu de pausa
    {
        if (menuOff || GameOverUIController.IsGameOverActive) return;

        if (Input.GetKeyDown(KeyCode.P) || Input.GetKeyDown(KeyCode.Escape)) //Condición tecla menu de pausa
        {
            if (pause != null && !pause.activeSelf && (options == null || !options.activeSelf))
            {
                Cursor.lockState = CursorLockMode.None; // desbloqueamos el cursor
                Cursor.visible = true; // hacemos visible el cursor
                Time.timeScale = 0; // pausamos el tiempo del juego
                PauseNarratorIfPlaying();
                pause.SetActive(true); // activamos el menú de pausa
                return;
            }
        }
        if (Input.GetKeyDown(KeyCode.Escape) && lvl1 == false)
        {
            Cursor.lockState = CursorLockMode.Locked; // bloqueamos el cursor
            Cursor.visible = false; // hacemos invisible el cursor
            Time.timeScale = 1; // reanudamos el tiempo del juego
            ResumeNarratorIfPaused();
            if (pause != null) pause.SetActive(false); // desactivamos el menú de pausa
            if (options != null) options.SetActive(false);
        }
    }

    public void RestartLevel()
    {
        narratorWasPaused = false;
        Time.timeScale = 1f;
        Cursor.lockState = CursorLockMode.Locked;
        Cursor.visible = false;
        DynamicGI.UpdateEnvironment();
        SceneManager.LoadScene(SceneManager.GetActiveScene().buildIndex);
    }

    public void ReturnToMainMenu()
    {
        narratorWasPaused = false;
        Time.timeScale = 1f;
        Cursor.lockState = CursorLockMode.None;
        Cursor.visible = true;
        DynamicGI.UpdateEnvironment();
        SceneManager.LoadScene(0);
    }
    public void Continue() // Metodo para continuar el juego
    {
        Cursor.lockState = CursorLockMode.Locked; // bloqueamos el cursor
        Cursor.visible = false; // hacemos invisible el cursor
        Time.timeScale = 1; // reanudamos el tiempo del juego
        ResumeNarratorIfPaused();
        pause.SetActive(false); // desactivamos el menú de pausa
    }
    public void PlayGame() // Metodo para iniciar el juego
    {
        Time.timeScale = 1f;
        if (ScreenFader.Instance != null)
        {
            ScreenFader.Instance.FadeOutAndLoadScene(sceneChange, 1.0f);
        }
        else
        {
            DynamicGI.UpdateEnvironment();
            SceneManager.LoadScene(sceneChange); // Cargamos la escena del juego con una variable para cambiarla desde el inspector
        }
    }
    public void Options() // Metodo para ir a las opciones
    {
        PauseNarratorIfPlaying();
        options.SetActive(true); // activamos el menú de opciones
        menu.SetActive(false); // desactivamos el menú principal
    }

    private void PauseNarratorIfPlaying()
    {
        if (narratorSource != null && narratorSource.isPlaying)
        {
            narratorSource.Pause();
            narratorWasPaused = true;
        }
    }

    private void ResumeNarratorIfPaused()
    {
        if (narratorWasPaused && narratorSource != null)
        {
            narratorSource.UnPause();
            narratorWasPaused = false;
        }
    }
    public void Back() // Metodo para volver al menu de pausa o principal dependiendo la escena
    {
        options.SetActive(false); // desactivamos el menú de opciones
        menu.SetActive(true); // activamos el menú principal
    }
    public void SetMusicVolume(float value)
    {
        PlayerPrefs.SetFloat(MUSIC_VOLUME_KEY, Mathf.Clamp01(value));
        PlayerPrefs.Save();
        AudioListener.volume = 1.0f;
        ApplyAllAudioVolumes();
    }

    public void SetSFXVolume(float value)
    {
        PlayerPrefs.SetFloat(SFX_VOLUME_KEY, Mathf.Clamp01(value));
        PlayerPrefs.Save();
        AudioListener.volume = 1.0f;
        ApplyAllAudioVolumes();
    }

    public void SetVolume(float value)
    {
        SetMusicVolume(value);
        SetSFXVolume(value);
    }

    public void ApplyAllAudioVolumes()
    {
        AudioListener.volume = 1.0f;
        float musicVol = CurrentMusicVolume;
        float sfxVol = CurrentSFXVolume;

        AudioSource[] sources = FindObjectsOfType<AudioSource>(true);
        for (int i = 0; i < sources.Length; i++)
        {
            AudioSource src = sources[i];
            if (src == null) continue;
            if (src.gameObject.name == "UIButtonSoundPlayer") continue;

            if (!baseAudioVolumes.TryGetValue(src, out float baseVol))
            {
                baseVol = src.volume;
                baseAudioVolumes[src] = baseVol;
            }

            bool isMusic = IsMusicAudioSource(src);
            src.volume = baseVol * (isMusic ? musicVol : sfxVol);
        }
    }

    public static bool IsMusicAudioSource(AudioSource src)
    {
        if (src == null) return false;
        string goName = src.gameObject.name;
        if (goName == "Audio_Ambiente_Menu" || goName == "Audio_Ambiente_Lvl1" || goName.Contains("Audio_Ambiente"))
        {
            return true;
        }
        if (src.clip != null)
        {
            string clipName = src.clip.name;
            if (clipName.IndexOf("Combat Arms Zombie Ambience", System.StringComparison.OrdinalIgnoreCase) >= 0 ||
                clipName.IndexOf("ambiente_level1", System.StringComparison.OrdinalIgnoreCase) >= 0)
            {
                return true;
            }
        }
        return false;
    }
    public void ExitGame() // Metodo para salir del juego
    {
        Application.Quit(); // Salimos del juego
    }
    public void ScreenVision()
    {
        if (Screen.fullScreen)
        {
            // Pasar a modo ventana con resolución 1270x720
            Screen.SetResolution(anchoVentana, altoVentana, FullScreenMode.Windowed);
        }
        else
        {
            // Volver a pantalla completa usando la resolución nativa del monitor actual
            int anchoNativo = Screen.currentResolution.width;
            int altoNativo = Screen.currentResolution.height;
            Screen.SetResolution(anchoNativo, altoNativo, FullScreenMode.FullScreenWindow);
        }
    }
}
