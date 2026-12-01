def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if not packages:
        return []
    names = set(packages)
    deps = {}
    for name, values in packages.items():
        unique = []
        for dep in values:
            if dep in names and dep not in unique:
                unique.append(dep)
        deps[name] = unique
    indegree = {name: len(deps[name]) for name in packages}
    reverse = {name: [] for name in packages}
    for name in packages:
        for dep in deps[name]:
            reverse[dep].append(name)
    ready = sorted(name for name in packages if indegree[name] == 0)
    result = []
    while ready:
        layer = ready
        ready = []
        result.extend(layer)
        new_ready = []
        for name in layer:
            for dependent in reverse[name]:
                indegree[dependent] -= 1
                if indegree[dependent] == 0:
                    new_ready.append(dependent)
        ready = sorted(new_ready)
    return result if len(result) == len(packages) else []
