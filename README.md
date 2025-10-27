# Book-Fold Art Instruction Creator

Generate book fold measurements from a cover image. The application trims and slices an uploaded image, then calculates the top and bottom fold depths (in centimetres) for each slice so you can create clean folded-book art.

## Features
- Upload cover images (`.jpg`, `.jpeg`, `.png`, `.gif`) and calculate fold measurements automatically.
- Validates book height and page count before processing.
- Displays results in a responsive, accessible table with measurements rounded to 0.1 cm.

## Requirements
- Python 3.10+ (written in 3.12)

All Python dependencies are listed in `requirements.txt`.

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application
### Development server (Flask)

```bash
python -m app.run
```
 OR, in a more productionized enviornment, use the gunicorn wrapper

```bash
gunicorn --bind 0.0.0.0:8000 wsgi:app
```
