import { useEffect, useRef, useState } from "react";
import Sheet from "./sheet";

function App() {
  const ws = useRef(null);
  const [cells, setCells] = useState({});
  const [version, setVersion] = useState(0);

  useEffect(() => {
    ws.current = new WebSocket("ws://127.0.0.1:8000/ws/sheet/1/");

    ws.current.onopen = () => {
      console.log("WebSocket connected");
    };

    ws.current.onmessage = (event) => {
      console.log("Received:", event.data);
      const op = JSON.parse(event.data);
      applyOperation(op);
      setVersion((v) => v + 1);
    };

    ws.current.onerror = (e) => {
      console.error("WebSocket error", e);
    };

    return () => ws.current.close();
  }, []);

  const applyOperation = (op) => {
    if (op.type === "SET_CELL") {
      setCells((prev) => ({
        ...prev,
        [op.cell]: op.value,
      }));
    }
  };

  const sendOperation = (cell, value) => {
    const op = {
      type: "SET_CELL",
      cell,
      value,
      baseVersion: version,
    };

    // optimistic update
    applyOperation(op);

    ws.current.send(JSON.stringify(op));
  };

  return (
    <div>
      <h2>Mini Google Sheet</h2>
      <Sheet cells={cells} onEdit={sendOperation} />
    </div>
  );
}

export default App;
