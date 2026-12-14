"""Medida de memoria en Windows sin dependencias: conjunto de trabajo (RSS) del proceso y su pico, y memoria física libre del sistema."""
import ctypes, ctypes.wintypes as w, threading, time
class PMC(ctypes.Structure): _fields_ = [('cb', w.DWORD), ('PageFaultCount', w.DWORD), ('PeakWorkingSetSize', ctypes.c_size_t), ('WorkingSetSize', ctypes.c_size_t), ('QuotaPeakPagedPoolUsage', ctypes.c_size_t), ('QuotaPagedPoolUsage', ctypes.c_size_t), ('QuotaPeakNonPagedPoolUsage', ctypes.c_size_t), ('QuotaNonPagedPoolUsage', ctypes.c_size_t), ('PagefileUsage', ctypes.c_size_t), ('PeakPagefileUsage', ctypes.c_size_t)]
_k = ctypes.WinDLL('kernel32', use_last_error=True); _p = ctypes.WinDLL('psapi', use_last_error=True); _k.GetCurrentProcess.restype = w.HANDLE; _p.GetProcessMemoryInfo.argtypes = [w.HANDLE, ctypes.POINTER(PMC), w.DWORD]
def _info():
    m = PMC(); m.cb = ctypes.sizeof(m)
    if not _p.GetProcessMemoryInfo(_k.GetCurrentProcess(), ctypes.byref(m), m.cb): raise OSError('GetProcessMemoryInfo')
    return m
def rss(): return _info().WorkingSetSize
def pico_proceso(): return _info().PeakWorkingSetSize
class MS(ctypes.Structure): _fields_ = [('dwLength', w.DWORD), ('dwMemoryLoad', w.DWORD), ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong), ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong), ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong), ('sullAvailExtendedVirtual', ctypes.c_ulonglong)]
def fisica_libre():
    m = MS(); m.dwLength = ctypes.sizeof(m); _k.GlobalMemoryStatusEx(ctypes.byref(m)); return m.ullAvailPhys, m.ullTotalPhys
class Muestreador:
    """Muestrea el RSS cada `dt` s en un hilo; `maximo` = pico en la ventana medida."""
    def __init__(s, dt=0.02): s.dt, s.max, s.n, s._stop = dt, 0, 0, threading.Event(); s.t = threading.Thread(target=s._run, daemon=True)
    def _run(s):
        while not s._stop.is_set(): s.max = max(s.max, rss()); s.n += 1; time.sleep(s.dt)
    def __enter__(s): s.max = rss(); s.t.start(); return s
    def __exit__(s, *a): s._stop.set(); s.t.join(); s.max = max(s.max, rss())
