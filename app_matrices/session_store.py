import numpy as np


def load_matrices(request):
    raw = request.session.get('matrices', {})
    return {name: np.array(values, dtype=float) for name, values in raw.items()}


def save_matrices(request, matrices):
    request.session['matrices'] = {
        name: value.tolist() for name, value in matrices.items()
    }
    request.session.modified = True


def load_historial(request):
    return request.session.get('matrices_historial', [])


def save_historial(request, historial):
    serializable = []
    for item in historial[-5:]:
        entry = {}
        for key, value in item.items():
            if isinstance(value, np.ndarray):
                entry[key] = value.tolist()
            else:
                entry[key] = value
        serializable.append(entry)
    request.session['matrices_historial'] = serializable
    request.session.modified = True
