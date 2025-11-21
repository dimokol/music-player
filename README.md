# Custom Music Player for TIDAL

A custom music player application built to provide a better experience than TIDAL's default application.

## Features (Planned)

- High-quality audio streaming from TIDAL
- Improved user interface
- Enhanced features for daily music listening

## Setup

### Prerequisites

- Python 3.8 or higher
- TIDAL subscription

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the authentication setup:
```bash
python src/auth.py
```

This will guide you through the OAuth login process and save your session.

3. Test the connection:
```bash
python test_connection.py
```

## Project Structure

```
music-player/
├── src/
│   ├── auth.py          # Authentication handling
│   ├── api_client.py    # TIDAL API client wrapper
│   └── player.py        # Music player logic
├── test_connection.py   # Connection test script
├── requirements.txt     # Python dependencies
└── README.md
```

## Development

This project uses the unofficial `tidalapi` Python library to interact with TIDAL's services.

## License

MIT
