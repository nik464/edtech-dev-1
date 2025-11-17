from indico.web.flask.util import url_for
from indico.web.flask.wrappers import IndicoBlueprint
from flask import render_template

bp = IndicoBlueprint(
    'custom_homepage',
    __name__,
    template_folder='templates',
    static_folder='static'
)

@bp.route('/custom-home')
def custom_home():
    return render_template('home.html')
