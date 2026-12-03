using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class IntermitentL : MonoBehaviour
{
    [Header("Referencias")]
    public Light flashlight;

    [Header("Intervalo entre eventos (Garantizado)")]
    public float minTimeBetweenFlickers = 4f;
    public float maxTimeBetweenFlickers = 10f;

    [Header("Configuración del Parpadeo")]
    public int minFlickerCount = 2;
    public int maxFlickerCount = 5;
    public float flickerSpeed = 0.06f;

    [Header("Apagón (Probabilidad 1 entre 10)")]
    public float minBlackoutDuration = 1.5f;
    public float maxBlackoutDuration = 3.5f;

    private float baseIntensity;
    private float timer;
    private float nextEventTime;
    private bool isEventRunning = false;

    private void Awake()
    {
        if (flashlight == null)
        {
            flashlight = GetComponent<Light>();
        }

        if (flashlight != null)
        {
            baseIntensity = flashlight.intensity;
        }
    }

    private void Start()
    {
        ResetTimer();
    }

    private void Update()
    {
        if (flashlight == null || isEventRunning) return;

        // Si el jugador apagó la linterna con la tecla F (enabled == false),
        // pausamos el contador y mantenemos la intensidad lista para cuando la encienda.
        if (!flashlight.enabled)
        {
            flashlight.intensity = baseIntensity;
            return;
        }

        timer += Time.deltaTime;
        if (timer >= nextEventTime)
        {
            StartCoroutine(FlickerAndBlackoutRoutine());
        }
    }

    private void ResetTimer()
    {
        timer = 0f;
        nextEventTime = Random.Range(minTimeBetweenFlickers, maxTimeBetweenFlickers);
    }

    private IEnumerator FlickerAndBlackoutRoutine()
    {
        isEventRunning = true;

        // 1. Parpadeo 100% garantizado
        int flickers = Random.Range(minFlickerCount, maxFlickerCount + 1);
        for (int i = 0; i < flickers; i++)
        {
            // Si el jugador la apaga a mitad del parpadeo, cancelamos limpiamente
            if (!flashlight.enabled)
            {
                AbortEvent();
                yield break;
            }

            flashlight.intensity = Random.Range(0f, baseIntensity * 0.25f);
            yield return new WaitForSeconds(flickerSpeed);

            if (!flashlight.enabled)
            {
                AbortEvent();
                yield break;
            }

            flashlight.intensity = baseIntensity;
            yield return new WaitForSeconds(flickerSpeed);
        }

        // 2. Probabilidad exacta de 1 entre 10 (0 a 9) para quedarse sin luz temporalmente
        if (Random.Range(0, 10) == 0)
        {
            float blackoutTime = Random.Range(minBlackoutDuration, maxBlackoutDuration);
            float elapsed = 0f;

            // Usamos intensity = 0 en lugar de enabled = false para no chocar con OnLight
            flashlight.intensity = 0f;

            while (elapsed < blackoutTime)
            {
                // Si el jugador presiona F para apagarla manualmente durante el fallo, salimos
                if (!flashlight.enabled)
                {
                    AbortEvent();
                    yield break;
                }

                elapsed += Time.deltaTime;
                yield return null;
            }

            // Destello de recuperación al terminar el apagón
            flashlight.intensity = baseIntensity * 0.3f;
            yield return new WaitForSeconds(0.08f);
        }

        // Restauramos intensidad normal y reiniciamos el contador para el próximo evento
        flashlight.intensity = baseIntensity;
        ResetTimer();
        isEventRunning = false;
    }

    private void AbortEvent()
    {
        flashlight.intensity = baseIntensity;
        ResetTimer();
        isEventRunning = false;
    }
}
   // private Light luz; // Variable para almacenar la referencia al componente Light de la luz que se va a parpadear
    //public float esperaMinima = 0.05f; // Tiempo mínimo apagada/encendida
   // public float esperaMaxima = 0.2f;  // Tiempo máximo apagada/encendida

    //void Start()
    //{
    //    // Obtiene la referencia al componente Light de la luz utilizando el método GetComponent, lo que permite controlar su estado (encendida o apagada) para crear el efecto de parpadeo
    //    luz = GetComponent<Light>();
    //    // Inicia la corrutina que controla el ciclo de parpadeo de la luz, lo que permite que la luz cambie de estado (encendida o apagada) de manera aleatoria para crear un efecto de parpadeo más natural y menos predecible
    //    StartCoroutine(CicloParpadeo());
   // }
    // Corrutina que controla el ciclo de parpadeo de la luz, alternando su estado (encendida o apagada) y esperando un tiempo aleatorio entre cada cambio de estado para crear un efecto de parpadeo más natural y menos predecible
    //IEnumerator CicloParpadeo()
    //{
    //    while (true) // Bucle infinito
     //   {
      //      // Cambia el estado (si está encendida, la apaga; si está apagada, la enciende)
     //       luz.enabled = !luz.enabled;
            
            // Espera un tiempo aleatorio para que el parpadeo no sea rítmico
      //      float tiempoAleatorio = Random.Range(esperaMinima, esperaMaxima);
        //    yield return new WaitForSeconds(tiempoAleatorio);
       // }
    //}
//}
