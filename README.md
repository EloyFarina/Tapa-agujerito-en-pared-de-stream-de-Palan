# Tapa agujerito pared de Palan

> **Digital spackle for your browser.**  
> **Tapa agujerito pared de Palan** is a real-time pixel-cloning desktop overlay designed to solve a critical UX flaw in Gabriel Nicolás Palandri's livestreams. Despite being one of the most beloved YouTubers and receiving a massive amount of donations, he remains notoriously reluctant to invest in a $5 tube of spackle. For viewers with OCD, that tiny hole in his wall becomes an unavoidable focal point that hijacks attention from the actual content. This Python utility lets you select the hole, dynamically clone the adjacent wall pixels, and apply a click-through overlay that follows your browser window.

## 🎥 Demo

<!-- ARRASTRA Y SUELTA TU VIDEO .MP4 AQUÍ EN EL EDITOR WEB DE GITHUB -->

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
   git clone [https://github.com/TU_USUARIO/tapa-agujerito-pared-de-palan.git](https://github.com/TU_USUARIO/tapa-agujerito-pared-de-palan.git)
   cd tapa-agujerito-pared-de-palan