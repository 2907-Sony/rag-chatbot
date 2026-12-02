import { useState } from "react";
import { IoSend, IoCheckmarkCircle} from 'react-icons/io5';
import ReactMarkdown from 'react-markdown';
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [status, setStatus] = useState("");




const handleUpload = async() => {
  if(!file){
    setStatus("Please select a file first!")
    return
  }
  setStatus("Uploading...")
  const formData = new FormData()
  formData.append('file', file)
  const response = await fetch(`${process.env.REACT_APP_API_URL}/upload`, {
    method: 'POST',
    body: formData
  })
  await response.json()
  setStatus("Uploaded successfully!")

}


const handleChat = async () => {
  if (!question) return
  setAnswer("Thinking......")
  try {
    const response = await fetch(`${process.env.REACT_APP_API_URL}/chat`, {
      method: 'POST',
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: question })
    })
    if (!response.ok) {
      setAnswer("The AI is busy right now. Please try again in a minute.")
      return
    }
    const data = await response.json()
    setAnswer(data.answer)
  } catch (error) {
    setAnswer("Couldn't reach the server. Try again in a minute.")
  }
}

  return (
    <div className="dotted-bg">
      <div style={{ textAlign: "center", marginBottom: "28px" }}>
        <span className="title-highlight">PDF Chatbot</span>
      </div>

      <div className="section-card">
        <div className="section-label">Upload Your PDF</div>
        <div className="upload-row">
          <div className="file-box">
            {file ? file.name : "No file selected...."}
          </div>
          <input
            type="file"
            accept=".pdf"
            onChange={(e) => setFile(e.target.files[0])}
            style={{ display: "none" }}
            id="fileInput"
          />
          <label
            htmlFor="fileInput"
            className="yellow-btn"
            style={{ cursor: "pointer" }}
          >
            Choose File
          </label>
          <button className="yellow-btn" onClick={handleUpload}>
            Upload
          </button>
        </div>
        <div style={{ fontSize: "12px", color: "#aaa", marginTop: "8px" }}>
          Status: {status} {status === 'Uploaded successfully!' && <IoCheckmarkCircle color="green" />}
        </div>
      </div>

      <div className="section-card">
        <div className="section-label">Ask a question</div>
        <div className="chat-box">
          {answer ? <ReactMarkdown>{answer}</ReactMarkdown> : "Answer will appear here......!"}
        </div>
        <div className="chat-input-row">
          <input
            className="chat-input"
            placeholder="Type your question here..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />
          <button className="send-btn" onClick={handleChat}><IoSend /></button>
        </div>
      </div>
    </div>
  );
}

export default App;
