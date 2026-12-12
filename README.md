<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/noche.svg">
  <img src="./assets/dia.svg" width="100%" alt="Aura Cárdenas · Programo y enseño a programar">
</picture>

¡Hola! Soy **Aura** 💜 Estudio Ingeniería de Sistemas en la **Universidad de Pamplona** y enseño programación a niños en **Kodland**.

En mis clases de Scratch me encanta cuando alguien pregunta «¿y si hacemos que…?». Así empiezan muchos de mis proyectos también. Me gusta trabajar con Python, explorar datos y salir a tomar el sol cuando necesito pensar un rato.

[Ver mis proyectos ↓](#mis-proyectos-en-equipo) · [Mi stack tecnológico ↓](#mi-stack-tecnológico) · [Estadísticas ↓](#mi-actividad-en-github) · [Mi bitácora](https://github.com/lucecita303/lucecita)

## 🎮 ¿Te quedas un minuto en mi clase?

Mi gatito está sobre **una sola estrella** que vale 10 puntos. Se queda quieto y el juego comprueba tres veces si la está tocando. Mira los bloques y elige tu respuesta.

```text
fijar puntos a 0
repetir 3 veces
    si el gatito toca la estrella
        sumar 10 a puntos
```

**¿Cuántos puntos aparecen en pantalla?**

<details>
<summary>🟣 10 puntos</summary>

¡Eso es lo que queremos que pase! Pero mira de nuevo los bloques. Después de sumar 10, ¿hay alguna instrucción que esconda la estrella o recuerde que ya la recogimos?

</details>

<details>
<summary>🟡 30 puntos</summary>

¡Exacto! El gatito sigue tocando la estrella en las tres vueltas.

<img src="./assets/puntos.svg" width="100%" alt="En la primera vuelta suma 10 puntos, en la segunda lleva 20 y en la tercera termina con 30.">

Para que solo sume una vez, podemos crear la variable `recogida`. Empieza en `no`. Si el gatito toca la estrella y `recogida` sigue en `no`, sumamos 10 y la cambiamos a `sí`.

</details>

<details>
<summary>🚌 ¿Y qué tiene que ver esto con pagar un tiquete?</summary>

Imagina que compras un pasaje, la página tarda y vuelves a pulsar «Pagar». ¿Cómo sabe la aplicación si le estás enviando el mismo intento otra vez?

En **Vía Andina**, cada intento de pago tiene un identificador. Cuando llega de nuevo una solicitud con el mismo identificador, recuperamos el intento que ya existe. A esta propiedad la llamamos **idempotencia**.

Es la misma idea que con nuestra estrella. Podemos recibir el mismo evento varias veces y contar su efecto una sola vez.

[Ver el código y las pruebas que preparé](https://github.com/yendersonedwin-cloud/transporte-intermunicipal/pull/14)

</details>

## Mis proyectos en equipo

<img src="./assets/eco.svg" width="28" height="28" alt="" align="absmiddle"> **[EcoClasifica](https://github.com/gjna2000/reciclador-residuos) · ¿En qué caneca va?**  
[Conecté la detección y la clasificación de residuos](https://github.com/gjna2000/reciclador-residuos/commit/8af2d38770c82dcb76c17a7d9bd2c6f9c681e2e2) y trabajé en las reglas para recomendar cómo separarlos. El clasificador distingue 12 categorías.

<img src="./assets/geoalerta.svg" width="28" height="28" alt="" align="absmiddle"> **[GeoAlerta IA](https://github.com/lucecita303/GeoAlerta) · ¿Cómo se estudia una ladera desde un mapa?**  
[Integré el visor en Folium y el contrato de datos](https://github.com/lucecita303/GeoAlerta/pull/1) para un piloto académico sobre susceptibilidad a deslizamientos en Monteadentro, Pamplona.

<img src="./assets/ceiba.svg" width="28" height="28" alt="" align="absmiddle"> **[Ceiba](https://github.com/DanielFelipeArenas/ceiba-lakehouse-retail-aws) · ¿Por qué importa un cero a la izquierda?**  
Al [integrar tres catálogos en AWS](https://github.com/DanielFelipeArenas/ceiba-lakehouse-retail-aws/pull/4), conservé los ceros iniciales de los códigos DANE para que cada municipio coincidiera con sus registros de ventas.

<img src="./assets/heat.svg" width="28" height="28" alt="" align="absmiddle"> **[heatBalance](https://github.com/lucecita303/heatBalance) · ¿Cómo consultar el hardware sin congelar la interfaz?**  
[Automaticé la lectura del uso de CPU y GPU en segundo plano](https://github.com/lucecita303/heatBalance/pull/5). La aplicación usa esos datos para estimar la temperatura de ambos componentes.

<img src="./assets/via.svg" width="28" height="28" alt="" align="absmiddle"> **[Vía Andina](https://github.com/yendersonedwin-cloud/transporte-intermunicipal) · ¿Qué pasa si rechazan mi pago?**  
[Implementé los reintentos de pago](https://github.com/yendersonedwin-cloud/transporte-intermunicipal/pull/14) para conservar la silla hasta que venza la reserva. Verifiqué el flujo con 16 pruebas en PostgreSQL.

## Mi stack tecnológico

Abre una tarjeta para ver cómo uso estas tecnologías en un proyecto.

<p align="center">
  <a href="https://github.com/lucecita303/renderSpringboot" title="Ver Chat en Java"><img src="./assets/stack/lenguajes.svg" width="395" alt="Lenguajes — Python · Java · C · JavaScript · SQL. Ver Chat en Java."></a>
  <a href="https://github.com/lucecita303/frontend_libreria" title="Ver Librería en React"><img src="./assets/stack/web.svg" width="395" alt="Desarrollo web — HTML · CSS · React · Django · Spring Boot. Ver Librería en React."></a>
  <a href="https://github.com/gjna2000/reciclador-residuos" title="Ver EcoClasifica"><img src="./assets/stack/ia.svg" width="395" alt="IA y visión artificial — PyTorch · Hugging Face · OpenCV · CUDA. Ver EcoClasifica."></a>
  <a href="https://github.com/DanielFelipeArenas/ceiba-lakehouse-retail-aws" title="Ver Ceiba"><img src="./assets/stack/datos.svg" width="395" alt="Datos y nube — PostgreSQL · PySpark · AWS Glue · S3 · Lambda. Ver Ceiba."></a>
  <a href="https://github.com/lucecita303/heatBalance" title="Ver heatBalance"><img src="./assets/stack/interfaces.svg" width="395" alt="Interfaces y gráficos — Streamlit · CustomTkinter · Folium · Matplotlib. Ver heatBalance."></a>
  <a href="https://github.com/yendersonedwin-cloud/transporte-intermunicipal" title="Ver Vía Andina"><img src="./assets/stack/herramientas.svg" width="395" alt="Herramientas y pruebas — Git · GitHub Actions · Docker · pytest · Render · Neon. Ver Vía Andina."></a>
</p>

<details>
<summary>🎓 Lo que enseño y lo que practico en la universidad</summary>

En mis clases uso **Scratch** y **Minecraft** para que los niños aprendan a programar creando juegos. En la universidad he trabajado con **C y OpenMP** para comparar programas secuenciales y paralelos. También he practicado programación funcional con **Haskell** y programación lógica con **Prolog**.

</details>

## Mi actividad en GitHub

<p align="center">
  <a href="https://github.com/lucecita303/lucecita303/tree/metricas" title="Consultar las cifras de actividad"><img src="https://raw.githubusercontent.com/lucecita303/lucecita303/metricas/actividad.svg" alt="Mis contribuciones, commits, pull requests, días activos y repositorios con commits en los últimos 12 meses. Abrir las cifras en texto." width="395"></a>
  <a href="https://github.com/lucecita303/lucecita303/tree/metricas#lenguajes-por-volumen-de-código" title="Consultar todos los lenguajes"><img src="https://raw.githubusercontent.com/lucecita303/lucecita303/metricas/lenguajes.svg" alt="Mis lenguajes más usados por bytes de código. Abrir la tabla completa con porcentajes." width="395"></a>
</p>

<details>
<summary>📊 ¿Cómo se calculan estas cifras?</summary>

GitHub Actions actualiza las tarjetas cada día. La primera resume los últimos 12 meses de actividad que registra GitHub.

Para los lenguajes sumo los bytes de código de mis repositorios públicos, incluidos los aportes del equipo. Excluyo los *forks* y este perfil. En Jupyter cuento solo las celdas de código y las agrupo por su lenguaje declarado.

[Ver todas las cifras](https://github.com/lucecita303/lucecita303/tree/metricas) · [Consultar las actualizaciones](https://github.com/lucecita303/lucecita303/actions/workflows/estadisticas.yml)

</details>

---

[Explorar mis repositorios](https://github.com/lucecita303?tab=repositories)
