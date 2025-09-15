<img width="1919" height="940" alt="Image" src="https://github.com/user-attachments/assets/e4b743a6-72f1-40c2-ac2d-5a3ff2e89ed6" />

<img width="1893" height="943" alt="Image" src="https://github.com/user-attachments/assets/170f9c20-5db4-4cc9-974c-a908deb7f275" />

<img width="1896" height="941" alt="Image" src="https://github.com/user-attachments/assets/80b8ed3f-da42-4efc-98ef-d74dc03759eb" />

<img width="1919" height="945" alt="Image" src="https://github.com/user-attachments/assets/9c44323f-029d-4185-88c5-ff742a007fbd" />

<img width="1892" height="937" alt="Image" src="https://github.com/user-attachments/assets/40993b81-df0a-4f6b-8c49-f7b153b2e40a" />

<img width="1897" height="945" alt="Image" src="https://github.com/user-attachments/assets/61ea9a9f-bfc3-486c-842f-a8a4d2e6c9de" />

#  TheFinalWhistle Flask App

## Table of Contents

1. [About](#about)
2. [Platform Overview](#platform-overview)
3. [Features](#features)
4. [Installation](#installation)
5. [Usage](#usage)
6. [Database](#database)
7. [Routes](#routes)
8. [Contributing](#contributing)
9. [License](#license)
10. [Contact](#contact)

---

## About

Ball Storage is a Flask web application that allows users to **register, log in, track player statistics, and view rankings**. Each user can manage their own stats (goals and position), and the app provides a ranking of all players based on goals scored.

It uses:

* Flask for web framework
* CS50 SQL library to avoid multi-threading issues with SQLite
* Flask-Session for session management
* Werkzeug for password hashing

---

## Platform Overview

TheFinalWhistle is the **football-focused social and competitive platform** integrated with the Ball Storage backend.
Key aspects of the platform:

* **Player Profiles:** Each player has a FIFA-style card with dynamic stats and a profile for sharing photos and videos.
* **Tournaments:** Weekly competitions for individuals and clans with live stat tracking.
* **Clans:** Players can create or join clans, recruit based on stats, and communicate within the team.
* **Leaderboards & Rewards:** Players and clans climb rankings, earn achievements, elite titles, and compete for rewards.
* **User Journey:**

  1. Sign up & create a profile
  2. Join or create a clan
  3. Compete in weekly tournaments
  4. Climb leaderboards & win rewards

The homepage includes **calls-to-action** for new users to join and links for existing users to join external community groups (e.g., WhatsApp).

---

## Features

* User registration and login
* Individual player profile pages
* Add and view player stats (goals and position)
* Player rankings sorted by goals
* Session management and authentication
* FIFA-style player cards and social sharing
* Clans for teams and tournaments
* Leaderboards and rewards system

---

## Installation

### Prerequisites

* Python 3.9+
* Flask
* Flask-Session
* Werkzeug
* CS50 library

### Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/LeuxSenpai/prototype01.git
   ```
2. Navigate to project folder:

   ```bash
   cd prototype01
   ```
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:

   ```bash
   flask run
   ```
5. Open your browser at `http://127.0.0.1:5000/`

---

## Usage

* Register a new user with a username and position
* Login with your credentials
* View your profile at `/player`
* View other players' profiles at `/player/<username>`
* Check the leaderboard at `/rank`
* Explore TheFinalWhistle homepage for tournaments, clans, and rewards

---

## Database

* SQLite database: `ballstorage.db`
* **Tables:**

  * `users`: `id`, `username`, `hash`
  * `player_stats`: `user_id`, `goals`, `position`

---

## Routes

| Route                | Methods   | Description                          |
| -------------------- | --------- | ------------------------------------ |
| `/`                  | GET       | Home page (requires login)           |
| `/login`             | GET, POST | Login page                           |
| `/logout`            | GET       | Logout user                          |
| `/register`          | GET, POST | Register new user                    |
| `/player`            | GET       | View logged-in player stats          |
| `/player/<username>` | GET       | View another player's profile        |
| `/rank`              | GET       | View ranking of all players by goals |
| `/signup`            | GET, POST | Landing / join page (homepage CTA)   |

---

## Contributing

1. Fork the project
2. Create a feature branch (`git checkout -b feature/NewFeature`)
3. Commit your changes (`git commit -m 'Add feature'`)
4. Push to the branch (`git push origin feature/NewFeature`)
5. Open a Pull Request

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

## Contact

Workaman Ahmed – [workamanahmed@gmail.com](mailto:workamanahmed@gmail.com)
Project Link: [https://github.com/LeuxSenpai/prototype01](https://github.com/LeuxSenpai/prototype01)

---
