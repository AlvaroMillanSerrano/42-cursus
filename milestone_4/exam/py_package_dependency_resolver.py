def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if not packages:
        return []
    result = []
    copy = {}
    for name, dependencies in packages.items():
        valid_deps = []
        for dep in dependencies:
            if dep in packages:
                valid_deps.append(dep)
        copy[name] = valid_deps
    while copy:
        prepared = []
        for name, dependencies in copy.items():
            if not dependencies:
                prepared.append(name)
        if not prepared:
            return []
        for name in sorted(prepared):
            result.append(name)
            copy.pop(name)
            for pkg, dependencies in copy.items():
                if name in dependencies:
                    dependencies.remove(name)
    return result      

if __name__ == "__main__":
    print(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}))  # Expected: ["driver", "database", "app"]
    print(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))  # Expected: ["A", "B", "C"]
    print(package_dependency_resolver({}))  # Expected: []
    print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))  # Expected: []
    print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))  # Expected: ["api", "web", "backend", "frontend"]