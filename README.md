<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/noche.svg">
  <img src="./assets/dia.svg" width="100%" alt="Aura Cárdenas · I code and teach kids to code.">
</picture>

Hi, I’m **Aura** 💜 I study Systems Engineering at **Universidad de Pamplona** in Colombia and teach kids to code at **Kodland**.

My favorite part of teaching Scratch is when a student asks, “What if we made it…?” That’s how a lot of my own projects start, too. I love working with Python, exploring data, and stepping outside for a little sunshine when I need to think.

[Team projects ↓](#team-projects) · [My tech stack ↓](#my-tech-stack) · [GitHub activity ↓](#github-activity) · [My learning journal](https://github.com/lucecita303/lucecita)

## 🎮 Got a minute for a Scratch lesson?

My kitten is standing on **one star** worth 10 points. The kitten stays still while the game checks three times whether it’s touching the star. Take a look at the blocks and pick an answer.

```text
set score to 0
repeat 3 times
    if touching the star
        change score by 10
```

**What score will you see on the screen?**

<details>
<summary>🟣 10 points</summary>

That’s the score we want! Take another look at the blocks. Once we add 10 points, does anything hide the star or tell the game we’ve already collected it?

</details>

<details>
<summary>🟡 30 points</summary>

Exactly! The kitten is still touching the star every time the game checks.

<img src="./assets/puntos.svg" width="100%" alt="The score goes from 10 points on the first check to 20 on the second and 30 on the third.">

To count the star just once, let’s create a variable called `collected` and set it to `no`. If the kitten is touching the star and `collected` is still `no`, we add 10 points and change it to `yes`.

</details>

<details>
<summary>🚌 What does this have to do with buying a bus ticket?</summary>

Imagine you’re buying a ticket. The page takes a while to load, so you tap “Pay” again. How can the app tell that you’re trying to make the same payment?

In **Vía Andina**, each payment attempt gets a unique ID. If another request comes in with the same ID, we look up the existing attempt. That’s **idempotency**.

Just like with our star, the same event can happen several times and still count only once.

[See my code and tests](https://github.com/yendersonedwin-cloud/transporte-intermunicipal/pull/14)

</details>

## Team projects

<img src="./assets/eco.svg" width="28" height="28" alt="" align="absmiddle"> **[EcoClasifica](https://github.com/gjna2000/reciclador-residuos) · Which bin does this go in?**  
[I connected the waste detector to the classifier](https://github.com/gjna2000/reciclador-residuos/commit/8af2d38770c82dcb76c17a7d9bd2c6f9c681e2e2) and helped write the rules that recommend a bin for each item. The classifier recognizes 12 types of waste.

<img src="./assets/geoalerta.svg" width="28" height="28" alt="" align="absmiddle"> **[GeoAlerta IA](https://github.com/lucecita303/GeoAlerta) · What can a map tell us about a hillside?**  
[I integrated the Folium map and the data contract](https://github.com/lucecita303/GeoAlerta/pull/1) for a university pilot study on landslide susceptibility in Monteadentro, Pamplona.

<img src="./assets/ceiba.svg" width="28" height="28" alt="" align="absmiddle"> **[Ceiba](https://github.com/DanielFelipeArenas/ceiba-lakehouse-retail-aws) · Why does a leading zero matter?**  
When I [integrated three data catalogs in AWS](https://github.com/DanielFelipeArenas/ceiba-lakehouse-retail-aws/pull/4), I kept the leading zeros in Colombia’s DANE municipality codes so each sale matched the right municipality.

<img src="./assets/heat.svg" width="28" height="28" alt="" align="absmiddle"> **[heatBalance](https://github.com/lucecita303/heatBalance) · How do we monitor hardware without freezing the app?**  
[I automated CPU and GPU usage tracking in the background](https://github.com/lucecita303/heatBalance/pull/5). The app uses those readings to estimate the temperature of each component.

<img src="./assets/via.svg" width="28" height="28" alt="" align="absmiddle"> **[Vía Andina](https://github.com/yendersonedwin-cloud/transporte-intermunicipal) · What if my payment is declined?**  
[I added payment retries](https://github.com/yendersonedwin-cloud/transporte-intermunicipal/pull/14) so passengers can try again without losing their seat before the reservation expires. I verified the flow with 16 tests using PostgreSQL.

## My tech stack

Click a card to see how I use these tools in a project.

<p align="center">
  <a href="https://github.com/lucecita303/renderSpringboot" title="View the Java chat app"><img src="./assets/stack/lenguajes.svg" width="395" alt="Languages — Python · Java · C · JavaScript · SQL. View the Java chat app."></a>
  <a href="https://github.com/lucecita303/frontend_libreria" title="View the React bookstore"><img src="./assets/stack/web.svg" width="395" alt="Web development — HTML · CSS · React · Django · Spring Boot. View the React bookstore."></a>
  <a href="https://github.com/gjna2000/reciclador-residuos" title="View EcoClasifica"><img src="./assets/stack/ia.svg" width="395" alt="AI and computer vision — PyTorch · Hugging Face · OpenCV · CUDA. View EcoClasifica."></a>
  <a href="https://github.com/DanielFelipeArenas/ceiba-lakehouse-retail-aws" title="View Ceiba"><img src="./assets/stack/datos.svg" width="395" alt="Data and cloud — PostgreSQL · PySpark · AWS Glue · S3 · Lambda. View Ceiba."></a>
  <a href="https://github.com/lucecita303/heatBalance" title="View heatBalance"><img src="./assets/stack/interfaces.svg" width="395" alt="UI and visualization — Streamlit · CustomTkinter · Folium · Matplotlib. View heatBalance."></a>
  <a href="https://github.com/yendersonedwin-cloud/transporte-intermunicipal" title="View Vía Andina"><img src="./assets/stack/herramientas.svg" width="395" alt="Tools and testing — Git · GitHub Actions · Docker · pytest · Render · Neon. View Vía Andina."></a>
</p>

<details>
<summary>🎓 What I teach and what I’m learning at university</summary>

In my classes, kids learn to code by making games in **Scratch** and **Minecraft**. At university, I’ve used **C and OpenMP** to compare the performance of sequential and parallel programs. I’ve also explored functional programming with **Haskell** and logic programming with **Prolog**.

</details>

## GitHub activity

<p align="center">
  <a href="https://github.com/lucecita303/lucecita303/tree/metricas" title="View my activity in numbers"><img src="https://raw.githubusercontent.com/lucecita303/lucecita303/refs/heads/metricas/actividad.svg" alt="My contributions, commits, pull requests, active days, and repositories with commits over the last 12 months. View the numbers as text." width="395"></a>
  <a href="https://github.com/lucecita303/lucecita303/tree/metricas#languages-by-code-volume" title="View all languages"><img src="https://raw.githubusercontent.com/lucecita303/lucecita303/refs/heads/metricas/lenguajes.svg" alt="My most used languages by bytes of code. View the full breakdown with percentages." width="395"></a>
</p>

<details>
<summary>📊 How are these numbers calculated?</summary>

GitHub Actions updates both cards daily. The first summarizes the last 12 months of activity recorded by GitHub.

For the language breakdown, I count bytes of code in my public repositories, including contributions from teammates. I exclude forks and this profile repository. For Jupyter notebooks, I count only code cells and group them by their declared language.

[See the full breakdown](https://github.com/lucecita303/lucecita303/tree/metricas) · [View workflow runs](https://github.com/lucecita303/lucecita303/actions/workflows/estadisticas.yml)

</details>

---

[Explore my repositories](https://github.com/lucecita303?tab=repositories)
