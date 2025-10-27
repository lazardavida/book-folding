import datetime

from flask import Blueprint, request, jsonify, abort, render_template
from PIL import Image

from ..lib.image_helper import slice_image, trim_image, get_slice_whitespace

upload_blueprint = Blueprint('upload', __name__)

@upload_blueprint.errorhandler(Exception)
@upload_blueprint.errorhandler(ValueError)
@upload_blueprint.errorhandler(AssertionError)
def handle_exception(error):
    response = jsonify(
        {
            "time": datetime.datetime.now(),
            "error": str(error),
            "message": "An error occured processing the request. Please check the parameters and try again."
        }
    ), 400
    return response

@upload_blueprint.route("/", methods=['GET'])
def index():
    return render_template('index.html')

@upload_blueprint.route('/', methods=['POST'])
def upload():

    # Only allow internal calls
    if request.remote_addr not in [ '127.0.0.1', '::1']:
        abort(403)

    # Get the form data
    try:
        uploaded_image = request.files.get('image', None)
        book_height = int(request.form.get('height', 0))
        pages_count = int(request.form.get('pages', 0))
        # Calc the number of folds/image slices
        fold_count = int(pages_count/2) if pages_count > 0 else 0

        assert book_height > 0
        assert fold_count > 0
        assert uploaded_image
    except AssertionError:
        abort(400)
    except ValueError:
        abort(400)
    except Exception:
        abort(400)

    # Store the uploaded image in memory for parsing
    if uploaded_image:
        results = []
        image = Image.open(uploaded_image)
        # Trim and slice the image
        trimmed_image = trim_image(image, vertical=False, tolerance=15)
        slices = slice_image(trimmed_image, fold_count)
        for index, slice in enumerate(slices):
            try:
                # Calculate top and bottom whitespace as a percentage of the slice size
                top_whitespace, bottom_whitespace = get_slice_whitespace(slice, tolerance=15) 
                top_fold = round(top_whitespace * book_height, 1)
                bottom_fold = round((1 - bottom_whitespace) * book_height, 1)
                assert top_fold <= bottom_fold
                results.append([index, top_fold, bottom_fold])
            except AssertionError:
                abort(400)
    response = {
        "time": datetime.datetime.now(),
        "results": results
    }

    return render_template('index.html', response=response)

    



