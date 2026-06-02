import re
class Router:
    def __init__(self):
        self.routes = []

    def add_route(self,path,handler, methods=None):
        pattern = re.sub(r"<(\w+)>", r"(?P<\1>[^/]+)", path)
        regex = re.compile(f"^{pattern}$")
        methods = methods or ["GET"]
        self.routes.append((regex, handler, methods))

    def match(self,path, method):
        for regex, handler, methods in self.routes:
            match = regex.match(path)
            if match and method in methods:
                return handler, match.groupdict()
        return None, {}