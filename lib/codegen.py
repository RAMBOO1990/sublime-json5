def settings_to_options(settings):
    return {
        "indent": settings.get("indent", 4),
        "ensure_ascii": settings.get("ensure_ascii", False),
        "sort_keys": settings.get("sort_keys", False),
    }


def json5_dump_code(indent=4, ensure_ascii=False, sort_keys=False):
    return (
        "import json, sys, json5; "
        "print(json5.dumps(json5.loads(sys.stdin.read()), "
        "indent={indent!r}, ensure_ascii={ensure_ascii!r}, "
        "sort_keys={sort_keys!r}))"
    ).format(indent=indent, ensure_ascii=ensure_ascii, sort_keys=sort_keys)


def minify_code(ensure_ascii=False, sort_keys=False):
    return (
        "import json, sys, json5; "
        "json.dump(json5.loads(sys.stdin.read()), sys.stdout, "
        "indent=None, separators=(',', ':'), "
        "ensure_ascii={ensure_ascii!r}, sort_keys={sort_keys!r})"
    ).format(ensure_ascii=ensure_ascii, sort_keys=sort_keys)
