# YouTube Streamer & Downloader

A full-stack web application that allows users to stream and download YouTube videos simultaneously. Built with **FastAPI** (Python) and **Angular** (TypeScript/Tailwind).

## 🚀 Tech Stack

  * **Backend:** FastAPI, Uvicorn, Pytubefix.
  * **Frontend:** Angular (Standalone Components), Tailwind CSS.
  * **Deployment:** Docker, Nginx (Multi-stage build).

-----

## 🛠️ How to Run

### Option A: Docker (Recommended)

The easiest way to run the project. No need to install Python or Node.js locally.

1.  Make sure you have **Docker Desktop** installed and running.
2.  Open a terminal in the project root.
3.  Run the orchestrator:
    ```bash
    docker-compose up --build
    ```
4.  Open your browser:
      * **App:** [http://localhost](http://localhost)

-----

### Option B: Manual Setup (For Development)

If you want to edit code and see changes instantly. You will need two separate terminals.

#### 1\. Backend (Terminal 1)

Requires **Python 3.10+**.

```bash
# Install dependencies
pip install -r requirements.txt

# Start the server (Host 0.0.0.0 is required for local network access)
uvicorn endpoint:app --reload --host 0.0.0.0 --port 8000
```

#### 2\. Frontend (Terminal 2)

Requires **Node.js 18+** and **Angular CLI**.

```bash
# Go to the frontend directory
cd youtube-downloader

# Install dependencies (first time only)
npm install

# Start the development server
npm start
```

  * **App:** [http://localhost:4200](http://localhost:4200)
  * **API:** [http://localhost:8000](http://localhost:8000)

-----

## 🧠 Educational Notes

### 1\. Backend: Streaming vs. Downloading

Most downloaders save the file to the server's disk first, then send it to the user. This is slow and consumes storage.

  * **This project uses Streaming:** We open a connection to YouTube and pipe the data chunks directly to the client browser using a Python **Generator** (`yield`).
  * **Result:** The download starts instantly, and the server RAM usage stays very low (\~8KB buffer).

### 2\. Frontend: Bypassing Security

Angular prevents embedding external videos (`<iframe>`) by default to prevent XSS attacks.

  * **DomSanitizer:** We use this service to explicitly tell Angular that the backend URL is safe to use in the video player.

### 3\. Docker: Multi-Stage Builds

If you look at the Frontend `Dockerfile`, you will see two stages:

1.  **Build Stage:** Uses a heavy **Node.js** image to compile the TypeScript code.
2.  **Production Stage:** Copies *only* the compiled HTML/JS/CSS files to a lightweight **Nginx** image.

<!-- end list -->

  * **Benefit:** The final image size is tiny (\~20MB) compared to the build environment (\~1GB).