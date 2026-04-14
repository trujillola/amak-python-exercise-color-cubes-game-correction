<!-- Improved compatibility of back to top link: See: https://github.com/othneildrew/Best-README-Template/pull/73 -->
<a name="readme-top"></a>
<!--
*** Thanks for checking out the Best-README-Template. If you have a suggestion
*** that would make this better, please fork the repo and create a pull request
*** or simply open an issue with the tag "enhancement".
*** Don't forget to give the project a star!
*** Thanks again! Now go create something AMAZING! :D
-->



<!-- PROJECT SHIELDS -->
<!--
*** I'm using markdown "reference style" links for readability.
*** Reference links are enclosed in brackets [ ] instead of parentheses ( ).
*** See the bottom of this document for the declaration of the reference variables
*** for contributors-url, forks-url, etc. This is an optional, concise syntax you may use.
*** https://www.markdownguide.org/basic-syntax/#reference-style-links
-->



<!-- PROJECT LOGO -->
<br />
<div align="center">

<h3 align="center">Color Cubes Game Exercise (Python)</h3>

  <p align="center">
    AMAS Exercise using the AMAK-Python framework
    <br />
    <a href="https://github.com/alexandreprl/amak-python"><strong>AMAK-Python Framework »</strong></a>
    <br />
    <br />
    <a href="https://github.com/alexandreprl/amak-python-exercise-color-cubes-game/issues">Report Bug</a>
    ·
    <a href="https://github.com/alexandreprl/amak-python-exercise-color-cubes-game/issues">Request Feature</a>
  </p>
</div>



<!-- ABOUT THE PROJECT -->
## About The Exercise

Given a warehouse divided in multiple areas and cubes of different colors, the goal is to group cubes of the same color
in the same area.
To do that, multiple robots are available. Each robot can move to any area and pick up a cube. The robot can then move
to another area and drop the cube.

<!-- GETTING STARTED -->
## Getting Started

### Prerequisites

* Click on "Use this template" then "Create a new repository"
* Clone your new repository
* Create a virtual environment `python -m venv .venv` (Optional)
* Activate the virtual environment: (Optional)
  * macOS/Linux: `source .venv/bin/activate`
  * Windows: `.venv\Scripts\activate`
* Install dependencies `pip install -r requirements.txt`
* Run the simulation `python simulation.py`

### Exercise 1

The exercise is to implement the robots' behavior to group cubes of the same color in the same area.

Areas do not have a specific color, they can receive cubes of any color.

Robots can only carry one cube at a time.
Robots cannot directly interact with each other.
Robots do not have a specific color, they can pick up cubes of any color.

The solution must work for any number of areas (greater than or equal to number of colors), colors, robots (>0) and
cubes.
The solution must support the addition/removal of robots, packages, colors, and areas at runtime.

