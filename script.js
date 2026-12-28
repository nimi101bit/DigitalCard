// Surprise images (same list and file names as the Python version)
const surpriseImages = [
  "boss1.jpeg",
  "boss2.jpeg",
  "boss3.jpeg",
  "boss4.jpeg",
  "boss5.jpeg",
  "boss6.jpeg",
  "boss7.jpeg",
  "boss8.jpeg",
  "kazzle.jpg",
  "kaz2.jpg",
  "kaz3.jpg",
  "poof.jpg"
];

const label8 = document.getElementById("label8");
const btn = document.getElementById("btn");

// Replaces the prompt text with a random 400x400 image on a #ece0ca background
function imgshow() {
  const choice = surpriseImages[Math.floor(Math.random() * surpriseImages.length)];

  label8.textContent = "";
  label8.classList.add("surprise");

  const img = document.createElement("img");
  img.src = choice;
  img.alt = "Surprise";
  img.width = 400;
  img.height = 400;

  label8.appendChild(img);
}

btn.addEventListener("click", imgshow);
