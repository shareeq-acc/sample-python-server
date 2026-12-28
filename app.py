from flask import Flask

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello, world!'

if __name__ == '__main__':
    app.run()

