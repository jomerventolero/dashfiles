# Troubleshooting

## An FPS overlay is drawn over dashfiles (RivaTuner, MSI Afterburner)

RivaTuner Statistics Server (RTSS) draws its overlay into every program that uses Direct3D, and dashfiles is one of them. You can
switch it off for dashfiles only; it keeps working in your games:

1. Open RivaTuner Statistics Server and press **Add** (the + at the bottom left).
2. Pick `dashfiles.exe` from `%LOCALAPPDATA%\dashfiles\current` (the portable copy: from its own `current` folder).
3. With that profile selected, set **Application detection level** to **None**.
4. Restart dashfiles, the Dock included.
