# 🎙️ Meeting Summarizer

A Streamlit-based web application that automatically transcribes meeting audio files and generates concise summaries, key decisions, and action items using OpenAI's Whisper for transcription and Google's Gemini AI for intelligent summarization.

## ✨ Features

- **Audio Transcription**: Uses OpenAI Whisper to accurately transcribe meeting audio
- **AI-Powered Summarization**: Leverages Google Gemini API (free tier) to generate:
  - Concise 5-line meeting summary
  - Key decisions made during the meeting
  - Action items with owners and deadlines
- **Multiple Audio Formats**: Supports MP3, WAV, M4A, and OGG files
- **User-Friendly Interface**: Built with Streamlit for easy interaction
- **Download Options**: Export transcripts and summaries as text files

## 🛠️ Technologies Used

- **Python 3.13+**
- **Streamlit** - Web interface
- **OpenAI Whisper** - Audio transcription
- **Google Gemini API** - AI summarization
- **PyDub** - Audio processing
- **FFmpeg** - Audio format conversion

## 📋 Prerequisites

1. **Python 3.13 or higher**
2. **FFmpeg** installed on your system
   - Windows: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH
   - macOS: `brew install ffmpeg`
   - Linux: `sudo apt-get install ffmpeg`
3. **Google Gemini API Key** (free tier available)
   - Get your free API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

## 🚀 Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/meeting-summarizer.git
cd meeting-summarizer
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

## 💻 Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Open your browser (should open automatically) to `http://localhost:8501`

3. In the sidebar:
   - Enter your Google Gemini API Key
   - Select the Whisper model (tiny, base, or small)

4. Upload your meeting audio file

5. Wait for the transcription and summary to be generated

6. Download the transcript or summary as needed

## 🔑 Getting Your Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Get API Key"
4. Copy the key and paste it in the app's sidebar

## 📁 Project Structure

```
meeting-summarizer/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file
└── README.md             # Project documentation
```

## ⚙️ Configuration

### Whisper Models
- **tiny**: Fastest, less accurate
- **base**: Balanced speed and accuracy (recommended)
- **small**: More accurate, slower

### Gemini Models
- **gemini-1.5-flash-latest**: Fastest response, good quality
- **gemini-1.5-pro**: Higher quality, slower

## 🐛 Troubleshooting

### "FFmpeg not found" error
Make sure FFmpeg is installed and added to your system PATH.

### Empty transcription
- Ensure the audio file contains clear speech
- Try using a larger Whisper model (base or small)
- Check that the audio file is not corrupted

### API errors
- Verify your Gemini API key is correct
- Check your internet connection
- Ensure you haven't exceeded the free tier limits

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 👨‍💻 Author

Created with ❤️ for Unthinkable

## 🙏 Acknowledgments

- OpenAI Whisper for excellent speech recognition
- Google Gemini for powerful AI summarization
- Streamlit for the amazing web framework
