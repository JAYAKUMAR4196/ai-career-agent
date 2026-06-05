import { useState, useEffect } from "react";
import { sendMessage } from "./api";
import ReactMarkdown from "react-markdown";

function Chat() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const saved = localStorage.getItem("chat_history");

    if (saved) {
      setMessages(JSON.parse(saved));
    }
  }, []);

  useEffect(() => {
    localStorage.setItem(
      "chat_history",
      JSON.stringify(messages)
    );
  }, [messages]);

  const handleSend = async () => {
    if (!message.trim()) return;

    const userMessage = {
      role: "user",
      text: message,
    };

    setMessages((prev) => [...prev, userMessage]);
    setMessage("");
    setLoading(true);

    try {
      const response = await sendMessage(message);

      const botMessage = {
        role: "assistant",
        text: response,
      };

      setMessages((prev) => [...prev, botMessage]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: "Backend connection failed.",
        },
      ]);
    }

    setLoading(false);
  };

  const clearChat = () => {
    setMessages([]);
    localStorage.removeItem("chat_history");
  };

  return (
    <div className="container">
      <div className="header">
        <h1>🤖 VJ AI</h1>

        <button onClick={clearChat}>
          Clear
        </button>
      </div>

      <div className="chat-box">
        {messages.map((msg, index) => (
          <div key={index} className={msg.role}>
            <ReactMarkdown>
              {msg.text}
            </ReactMarkdown>
          </div>
        ))}

        {loading && (
          <div className="assistant">
            Thinking...
          </div>
        )}
      </div>

      <div className="input-area">
        <input
          value={message}
          placeholder="Ask VJ AI anything..."
          onChange={(e) =>
            setMessage(e.target.value)
          }
          onKeyDown={(e) =>
            e.key === "Enter" &&
            handleSend()
          }
        />

        <button onClick={handleSend}>
          Send
        </button>
      </div>
    </div>
  );
}

export default Chat;