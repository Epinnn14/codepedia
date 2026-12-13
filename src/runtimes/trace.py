"""Runs a program one line at a time for the step-through view and records, before every line,
the call stack with each frame's variables and how much the program had printed so far.
Called by python.worker.ts as __codepedia_trace(source, globals); returns the steps as JSON."""


def __codepedia_trace(source, g, limit=500, filename="/home/pyodide/main.py"):
    import io, json, sys, types

    class _Limit(Exception):
        pass

    steps = []
    labels = {}
    keep = []  # objects that got a label stay alive, so Python never reuses their id for another
    buf = io.StringIO()
    simple = (int, float, complex, str, bool, bytes, type(None), range)

    def text(v):
        if isinstance(v, types.FunctionType):
            return f"function {v.__name__}"
        if isinstance(v, type):
            return f"class {v.__name__}"
        try:
            r = repr(v)
        except Exception:
            r = f"<{type(v).__name__}>"
        return r if len(r) <= 80 else r[:77] + "..."

    def label(v):
        if isinstance(v, simple) or isinstance(v, (types.FunctionType, type, types.ModuleType)):
            return None
        k = id(v)
        if k not in labels:
            labels[k] = len(labels) + 1
            keep.append(v)
        return labels[k]

    def frames(top):
        out = []
        f = top
        while f is not None and f.f_code.co_filename == filename:
            items = []
            for k, v in list(f.f_locals.items()):
                if k.startswith("__") or isinstance(v, types.ModuleType):
                    continue
                items.append([k, text(v), label(v), type(v).__name__])
            name = f.f_code.co_name
            out.append({"name": "global" if name == "<module>" else name, "line": f.f_lineno, "vars": items})
            f = f.f_back
        out.reverse()
        return out

    def record(frame, event, extra=None):
        if len(steps) >= limit:
            raise _Limit
        s = {"line": frame.f_lineno, "event": event, "frames": frames(frame), "out": len(buf.getvalue())}
        if extra:
            s.update(extra)
        steps.append(s)

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != filename:
            return None
        if event == "line":
            record(frame, "line")
        elif event == "return":
            record(frame, "return", {"value": text(arg)})
        return tracer

    error = None
    stopped = False
    real_out = sys.stdout
    sys.stdout = buf
    try:
        code = compile(source, filename, "exec")
        sys.settrace(tracer)
        exec(code, g)
    except _Limit:
        stopped = True
    except SystemExit:
        pass
    except BaseException as e:  # the program's own error is part of what the learner steps through
        import traceback
        tb = e.__traceback__
        line = None
        while tb is not None:
            if tb.tb_frame.f_code.co_filename == filename:
                line = tb.tb_lineno
            tb = tb.tb_next
        if isinstance(e, SyntaxError):
            line = e.lineno
        error = {"line": line, "message": "".join(traceback.format_exception_only(type(e), e)).strip()}
    finally:
        sys.settrace(None)
        sys.stdout = real_out
    printed = buf.getvalue()
    real_out.write(printed)
    return json.dumps({"steps": steps, "output": printed, "error": error, "stopped": stopped, "limit": limit})
