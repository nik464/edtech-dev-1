from indico.core.plugins import IndicoPlugin

class CustomHomepagePlugin(IndicoPlugin):
    """Custom homepage plugin"""
    def init(self):
        self.template_hook('homepage:body', self.inject_homepage)

    def inject_homepage(self, **kwargs):
        return self.render_template('custom_homepage.html')
