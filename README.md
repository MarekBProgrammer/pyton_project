# flower clicker

a simple desktop clicker game built with python using `pygame-ce` and `pygame_gui`.

## project description

the goal of this project is to create a working graphical desktop application where the player earns points by clicking an animated flower and invests them in upgrades to increase both active (per-click) and passive (per-second) point generation.

## scope and features

* **animated clicker:** an interactive flower that scales on click and rotates smoothly based on `delta time`.
* **points system:** tracks points earned from clicks as well as passive income generated automatically over time.
* **scrollable shop (`UIScrollingContainer`):** dynamically generated list of upgrades driven by a data structure (list of dictionaries), making it easy to add or modify items.
* **dynamic pricing:** purchasing an upgrade automatically increases its cost by 25% and updates the button label.
* **clean interface:** dedicated areas for the flower clicker, point counter, and upgrade shop.

## requirements and running the project

1. install the required libraries (make sure not to have regular `pygame` installed alongside `pygame-ce`):
   ```bash
   pip install pygame-ce pygame_gui
2. make sure kwiat.png is placed in the same directory as the main python script.
3. run the game:
    python main.py

##expected results:

a stable, functional desktop application written in python featuring proper event handling, frame-rate-independent animations (delta time), and a scalable upgrade shop ui.
