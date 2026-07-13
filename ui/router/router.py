from ui.documentation.main_view import DocumentationView
from ui.search.main_view import SearchView


class UIRouter:

    @staticmethod
    def documentation():

        return DocumentationView()

    @staticmethod
    def search():

        return SearchView()
