import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [data, setData] = useState({
    status: "ALERT",
    drowsiness_score: 0,
    blink_count: 0,
    yawn_count: 0,
    safety_message: "Loading..."
  });

  const getStatus = async () => {
    try {
      const response = await fetch(
        "http://127.0.0.1:5000/api/status"
      );

      const result = await response.json();

      setData(result);
    } catch (error) {
      console.error("Backend connection error:", error);
    }
  };

  useEffect(() => {
    getStatus();

    const interval = setInterval(getStatus, 1000);

    return () => clearInterval(interval);
  }, []);

  const simulateDrowsiness = async () => {
    await fetch(
      "http://127.0.0.1:5000/api/test-drowsy"
    );

    getStatus();
  };

  const resetStatus = async () => {
    await fetch(
      "http://127.0.0.1:5000/api/reset"
    );

    getStatus();
  };

  return (
    <div className="app">

      <header className="header">
        <h1>Driver Safety Assistant</h1>
        <p>
          GenAI-Powered Real-Time Drowsiness Detection
        </p>
      </header>

      <main className="dashboard">

        <section className="status-card">

          <h2>Driver Status</h2>

          <div
            className={`status ${data.status.toLowerCase()}`}
          >
            {data.status}
          </div>

          <p>
            Drowsiness Score:{" "}
            {data.drowsiness_score}
          </p>

          <div className="buttons">

            <button onClick={simulateDrowsiness}>
              Simulate Drowsiness
            </button>

            <button onClick={resetStatus}>
              Reset
            </button>

          </div>

        </section>


        <section className="stats">

          <div className="stat-card">
            <h3>👁 Blinks</h3>
            <strong>
              {data.blink_count}
            </strong>
          </div>

          <div className="stat-card">
            <h3>🥱 Yawns</h3>
            <strong>
              {data.yawn_count}
            </strong>
          </div>

          <div className="stat-card">
            <h3>⚠ Fatigue Score</h3>
            <strong>
              {data.drowsiness_score}
            </strong>
          </div>

        </section>


        <section className="safety-card">

          <h2>Safety Assistant</h2>

          <p>
            {data.safety_message}
          </p>

        </section>

      </main>

    </div>
  );
}

export default App;