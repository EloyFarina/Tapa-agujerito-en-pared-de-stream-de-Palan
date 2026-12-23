# Tapa agujerito en pared de stream de Palan

> **Digital spackle for your browser.**  
> **Tapa agujerito pared de Palan** is a real-time pixel-cloning desktop overlay designed to solve a critical UX flaw in Gabriel Nicolás Palandri's livestreams. Despite being one of the most beloved YouTubers and receiving a massive amount of donations, he remains notoriously reluctant to invest in a $5 tube of spackle. For viewers with OCD, that tiny hole in his wall becomes an unavoidable focal point that hijacks attention from the actual content. This Python utility lets you select the hole, dynamically clone the adjacent wall pixels, and apply a click-through overlay that follows your browser window.

## 🎥 Demo

[![Demo Tapa agujerito pared de Palan](https://img.youtube.com/vi/ecZa_wJOEjQ/maxresdefault.jpg)](https://www.youtube.com/watch?v=ecZa_wJOEjQ)
[![Demo 2 Tapa agujerito pared de Palan](https://img.youtube.com/vi/2hq6PaoC65k/maxresdefault.jpg)](https://youtu.be/2hq6PaoC65k)

## ✨ Features

* **Window tracking:** Automatically detects and follows your selected Chrome or Firefox window. Move it and the patch follows; minimize it and the patch hides.
* **Multi-monitor support:** Works seamlessly across any number of displays and screen arrangements (including secondary monitors with negative coordinates).
* **Visual region selector:** Draw a yellow box directly over the hole with your mouse.
* **Adjacent pixel cloning:** Copies the same-sized area from either the left or right side in real time (~60 FPS).
* **Click-through overlay:** Keep scrolling and clicking inside the browser right underneath the patch.

## 🛠️ Prerequisites

* **Operating System:** Windows (recommended for `pygetwindow` and screen capture compatibility).
* **Python:** 3.8 or higher.

## 🚀 Installation & Usage

1. Clone this repository:
   ```bash
   git clone https://github.com/EloyFarina/Tapa-agujerito-en-pared-de-stream-de-Palan.git
   cd Tapa-agujerito-en-pared-de-stream-de-Palan
   ```

2. Install the required libraries:
   ```bash
   pip install -r .\requirements.txt
   ```

3. Run the app:
   ```bash
   python TapaAgujeritoEnParedDePalan.py
   ```

### How to use it
1. Pick your Chrome or Firefox window from the dropdown menu (hit `↻` if it doesn't show up).
2. Choose whether to clone pixels from the **Izquierda** (Left) or **Derecha** (Right).
3. Click **"3. Marcar rectángulo sobre el agujero"** and drag a rectangle over the hole.
4. Click **"Quitar parche"** whenever you want to remove the overlay.

## 📦 Built With
* [PyQt6](https://pypi.org/project/PyQt6/) — GUI and transparent click-through overlay.
* [mss](https://pypi.org/project/mss/) — High-speed screen capture.
* [NumPy](https://numpy.org/) — Fast pixel array manipulation.
* [PyGetWindow](https://pypi.org/project/PyGetWindow/) — Browser window detection and tracking.

## 📝 License
This project is licensed under the MIT License.
