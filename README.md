<p align="center">
  <img src="crates/rf-app/assets/dashfiles-wordmark.svg" alt="DashFiles" height="84">
</p>

<p align="center">
  <b>A blazing-fast, GPU-accelerated file manager that never waits on the disk.</b><br>
  Tabs, dual panes, archives that open like folders, and instant previews on <kbd>Space</kbd>.<br>
  Written in Rust for Windows, macOS (beta), and Linux (beta).
</p>

<table align="center">
  <tr>
    <td align="center" width="25%"><h3>0.1 s</h3>to open a folder of 100,000 files<br><sub>File Explorer: 1.15 s</sub></td>
    <td align="center" width="25%"><h3>17×</h3>faster copying of 10,000 small files<br><sub>1.0 s, File Explorer: 17 s</sub></td>
    <td align="center" width="25%"><h3>0.02 s</h3>to send 20,000 files to the Recycle Bin<br><sub>Windows' own engine: 2.3 s</sub></td>
    <td align="center" width="25%"><h3>10×</h3>faster RAR than the official UnRAR<br><sub>via rarchive</sub></td>
  </tr>
</table>

<p align="center">
  <a href="https://github.com/jomerventolero/dashfiles/releases"><img alt="Releases" src="https://img.shields.io/github/v/release/jomerventolero/dashfiles?label=release&labelColor=0f172a&color=22d3ee"></a>
  <img alt="Windows 11, x64 and ARM64" src="https://img.shields.io/badge/Windows_11-x64_%7C_ARM64-1e293b?labelColor=0f172a">
  <img alt="macOS 26 on Apple silicon and Intel, beta" src="https://img.shields.io/badge/macOS_26-Apple_silicon_and_Intel_(beta)-1e293b?labelColor=0f172a">
  <img alt="Linux, x86-64 and ARM, beta" src="https://img.shields.io/badge/Linux-x86--64_%7C_ARM_(beta)-1e293b?labelColor=0f172a">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-1e293b?labelColor=0f172a"></a>
</p>

<p align="center">
  <a href="https://github.com/jomerventolero/dashfiles/releases"><img alt="GitHub Releases" src="https://img.shields.io/badge/Download_from_Releases-0284C7?style=for-the-badge&logo=github&logoColor=white"></a>
  <a href="#linux-beta"><img alt="Linux (beta)" src="https://img.shields.io/badge/Linux_(beta)-1E293B?style=for-the-badge&logo=linux&logoColor=white"></a>
</p>

## How fast

<img alt="Opening folders: dashfiles against File Explorer, Files, Arke and Sigma" src="docs/readme/compare-speed.png" width="100%">

A folder of 100,000 files opens in 101 ms while dashfiles runs in the background (Settings › dashfiles and Windows), and in 237 ms from a
cold start of the app; File Explorer takes 1.15 s. dashfiles was the fastest of every file manager we measured, Arke included,
on every folder, both from a cold start and while running in the background. The numbers come from the speed test built into
the app, Settings › System › Diagnostics, so you can check them on your own PC.

<details>
<summary><b>Every measurement, and how it was taken</b></summary>

#### Opening a folder

Time from starting the app to the folder's list standing still, in a new window. Median of three runs after a warm-up; the folder
and the programs are already in Windows' file cache for every app. "In the background": the app's process was already running, as
dashfiles, Arke and Files keep it by default (dashfiles: Settings › dashfiles and Windows › Keep running in the background when the window is closed). "From scratch":
no process of the app was running.

| Folder | dashfiles, in the background | dashfiles, from scratch | File Explorer | [Files](https://files.community) (in the background) | [Arke](https://github.com/Koimsurai/Arke), in the background | Arke, from scratch | [Explorer++](https://explorerplusplus.com) | [Double Commander](https://doublecmd.sourceforge.io) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| Empty folder | **52 ms** | 180 ms | 972 ms | 700 ms | 74 ms | 291 ms | 494 ms | 544 ms |
| 1,000 files | **52 ms** | 195 ms | 1,147 ms | 1,489 ms | 78 ms | 300 ms | 824 ms | 590 ms |
| 10,000 files | **55 ms** | 216 ms | 1,088 ms | 1,707 ms | 84 ms | 313 ms | 1,986 ms | 589 ms |
| 100,000 files | **101 ms** | 237 ms | 1,148 ms | 3,962 ms | 111 ms | 362 ms | 14,913 ms | 1,395 ms |
| 2,000 pictures | **49 ms** | 191 ms | 1,152 ms | 1,401 ms | 51 ms | 302 ms | 839 ms | 548 ms |
| Memory with 100,000 files listed | 52 MB | 63 MB | 87 MB | 278 MB | 73 MB | 66 MB | 226 MB | 140 MB |

[Sigma File Manager](https://github.com/aleksey-hoffman/sigma-file-manager) starts in 346 ms; it can't be told which folder to open,
so it has no row of its own. Measured on one machine (Ryzen 7 9800X3D, 32 GB, NVMe SSD, Windows 11): dashfiles 1.1.5, Files 4.3 and
Arke 0.12 on 2026-12-08; File Explorer (except the empty folder), Explorer++ and Double Commander on 2026-12-02. Memory is the private working set of the window's
own process (Task Manager's figure); for apps with several processes it counts only that one.

#### A 100,000-file folder that keeps changing

The folder open, one file selected, then about 1,000 files renamed per second in the background
for 5 seconds:

| | |
|---|--:|
| Launch to a listed folder (100,001 files) | 315 ms |
| The list follows the changes | every ~750 ms |
| Re-reading the folder (background thread) | ~70 ms |
| Work on the UI thread per update | 7–8 ms |
| Selection and cursor | stay on the selected file |

Frame times while the same folder is scrolled down and back up for 7.7 s, the selection (and so the
preview pane) moving every half second, about 680 files a second renamed in the background, on a
200 Hz display:

| | median | p95 | p99 | worst |
|---|--:|--:|--:|--:|
| Frame cost on the UI thread | 2.1 ms | 4.6 ms | 7.9 ms | 16.8 ms |
| Time between frames | 3.3 ms | 5.3 ms | 9.9 ms | 17.3 ms |

2,182 frames in 7.7 s; one gap longer than a 60 Hz frame. Measure it yourself with
`DASHFILES_TRACE_LIVE=1` and `RUST_LOG=warn,rf_app=info`, and log frames with
`GPUI_FRAME_LOG=frames.tsv`.

#### New tab in an open window

| Folder | Time to a settled list |
|---|--:|
| 1,000 files | ~48 ms |
| 10,000 files | ~46 ms |
| 100,000 files | ~129 ms |

Each extra tab costs about 3 MB of memory (1 tab: ~32 MB, 25 tabs: ~103 MB).

#### Search by file name

dashfiles keeps a name index of the local drives and answers searches from it. Searching every
subfolder of a user folder with 3.6 million files and folders for "rapor", timed until the results
on screen stopped changing:

| | Time |
|---|--:|
| dashfiles 0.4 | **0.38 s** |
| File Explorer | 1.8 s (its fastest of 4 runs; the others took 11–32 s) |

The index stores each different name once: a drive with 4.8 million entries but 490 thousand
different names takes 61 MB. A folder watcher keeps it current while dashfiles runs; between runs,
NTFS's change journal (read without administrator rights) says which folders changed, so a start
lists only those again: 0.2 s for C: here, where a walk takes 30 s. App data, caches,
`node_modules` and `.git` are left out (each can be let in, under Settings › Search › Search in folders); a search
started inside one walks the disk:

| `*.dll` under `C:\Windows` (342,492 items, 116,851 folders, cache warm) | Time |
|---|--:|
| dashfiles | **7.8 s** |
| `dir /s /b` | 53 s |
| PowerShell `Get-ChildItem -Recurse` | 105 s |

It searches on six background-priority threads, so the rest of the machine stays responsive, and
doesn't follow junctions, which is why it finds 454 fewer duplicates.

#### Preview with Space (DirectLook)

| File | Content ready, from the key press |
|---|--:|
| JPEG, 3840 × 2160 | 24–86 ms |
| Source code, syntax-highlighted | 23–44 ms |
| 7z archive (contents listed) | 19–31 ms |
| MP3 (tags, lyrics) | 27–32 ms |
| H.264 video, 1080p | first frame in 146–185 ms |

#### Archives

Reading RAR with [rarchive](https://github.com/gelenmedya/rarchive), our own engine, against the
official UnRAR (decode and check every CRC, archives in the file cache):

| Archive | UnRAR | rarchive |
|---|--:|--:|
| 1.3 GB, 32 MB dictionary, 195 files | 2.79 s | **0.28 s** (10×) |
| 400 MB solid | 0.95 s | **0.21 s** (4.5×) |
| 400 MB, 520 files | 1.03 s | **0.063 s** (16×) |

#### Copying

<img alt="Copying: dashfiles against File Explorer, robocopy, FastCopy and TeraCopy" src="docs/readme/copy-speed.png" width="100%">

From one NVMe SSD to another (C: to E:), each tool until it says it is done, median of three:

| | dashfiles | File Explorer / Files (Windows' engine) | robocopy | FastCopy 5.12 | TeraCopy |
|---|--:|--:|--:|--:|--:|
| 10,000 small files (40 MB) | **1.0 s** | 17.0 s | 3.0 s | 5.1 s | 5.3 s |
| 150 photos and clips (3.3 GB) | **0.70 s** | 1.32 s | 1.11 s | 0.98 s | 3.02 s |
| One 4.3 GB file | 1.53 s | 1.92 s | 1.73 s | **1.35 s** | 3.41 s |
| 10,000 small files to a DRAM-less SSD (exFAT) | 3.9 s | 44.9 s | **3.6 s** | 32.5 s | 17.4 s |

On a spinning disk (also in a USB enclosure) dashfiles copies one file at a time, as File Explorer does.

#### Deleting and extracting

| | dashfiles | Windows' engine (File Explorer) |
|---|--:|--:|
| 20,000 files (2.48 GB) to the Recycle Bin | **0.02 s** | 2.3 s |
| Extracting a ZIP of 10,000 files | **3.2 s** | 26.2 s |

The Recycle Bin race is [Arke's own](https://github.com/Koimsurai/Arke/blob/main/docs/benchmarks.md): 20 folders of 1,000 files,
timed from the Delete key until the folder is gone. Arke 0.12 took 22 ms on the same files (median of three; dashfiles 19 ms).

The copy engine handles name conflicts itself
(replace, skip or keep both), pauses and resumes, can verify every copy byte by byte and can cap its
speed. `dashfiles copy <items> --to <folder>` runs it from a terminal. The copy test script is
`crates/rf-win/examples/copybench.rs`.

All numbers: one machine (Ryzen 7 9800X3D, 32 GB, NVMe SSD, Windows 11), November and December 2026.

</details>

## What it does

- **Browsing.** Tabs you can drag out into a window, saved sessions, dual pane, Details, grid, list,
  column and Photos views, grouping, a preview pane, colour tags, the Shelf, network shares, FTP and SFTP.
- **Files.** Undo and redo, bulk rename, folder sizes on demand, disk usage with a treemap, the full
  Explorer context menu, drag and drop with every other app.
- **Archives.** ZIP, 7z, RAR, tar and ISO open like folders; ZIP, 7z and tar can be edited inside.
- **Cloud.** With the hyperdrive add-on, Google Drive, OneDrive, Dropbox and the other services rclone
  knows open as places in the sidebar and in tabs, and their copies show in the Status Center.
- **Convert.** Right-click › Convert turns pictures, sound, video, documents, tables and archives into
  other formats.
- **Search.** A name index of your drives, and quick search (<kbd>Alt</kbd>+<kbd>Space</kbd>) for
  apps, files, bookmarks and Windows' settings.
- **Windows.** Optionally the default file manager, including <kbd>Win</kbd>+<kbd>E</kbd> and other
  apps' Open and Save dialogs. The Dock, Start and the desktop, even in place of Explorer (that
  last way, the shell mode, is still experimental).
- **49 languages**, following the system's.

<details>
<summary><b>Every feature in detail</b></summary>

**Browsing.** Tabs you can drag to reorder or pull out into a new window; a tab can be pinned and
given a name. Save a window's tabs,
split panes included, as a named session and open it again later. A new tab opens Home or the folder
you are in (Settings › Tabs and windows). Dual pane. Details, grid, list and column views (the list can fill
column by column, as Explorer's does), a Photos view that lays pictures out at their own shapes
(<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>6</kbd>), compact items like Explorer's compact view, grouping,
a preview pane, search, colour tags, the Shelf, libraries, network shares, FTP and SFTP (a server's
folders open in a tab). Details can be sorted by several columns: <kbd>Shift</kbd>+click a second
heading. Thumbnails are kept on disk, so a folder opens faster the second time (Settings › System › Performance).
A Git status column. Folder sizes on demand: click "Calculate size"; they are remembered across restarts and can
show size on disk. "Show disk usage" on a folder or drive lists what takes the space, biggest first,
next to a treemap you can click through, and finds files with the same content so the extra copies
can go to the Recycle Bin, keeping one of each. Virtual folders such as Libraries and Gallery open in
dashfiles, and devices Windows lists under This PC (phones over USB or Phone Link) appear under
Devices on the Home page. Cloud folders Windows knows (OneDrive, Proton Drive, Dropbox, MEGA and
others) are in the sidebar.

**Files.** Undo and redo for renames, copies, moves, deleting to the Recycle Bin and folder
flattening. Bulk rename. Duplicate, copy or move to the other pane, and paste copied text or a
picture as a new file. Compare the two panes' folders (<kbd>Shift</kbd>+<kbd>F2</kbd>): what the other
folder lacks, has newer, older or of another size is marked, "Select what's different" selects what to
copy, and "Compare the panes' contents too" reads the files that still look the same. Times two seconds
apart count as the same (FAT keeps them to two seconds), but a FAT or exFAT drive can store local time:
files copied there before a daylight saving change can then show as an hour newer or older. The full Explorer context menu with Send to, drag and drop with Explorer, the
desktop, browsers and Outlook, and drop targets on tabs, pinned folders, folders and programs. Send
files to your other computers with [Ferry](#ferry), and download with [HyperDownload](#hyperdownload).

**Archives.** ZIP, 7z, RAR, the tar family and ISO open like folders, password-protected ZIP, 7z
and RAR included. Add, delete and rename inside ZIP, 7z and tar. Create ZIP, 7z and tar.zst on every
core. Reading is done by [rarchive](https://github.com/gelenmedya/rarchive), our own pure-Rust
engine (also [on crates.io](https://crates.io/crates/rarchive)): it decodes a 1.3 GB WinRAR archive
ten times faster than UnRAR.

**Convert.** Right-click › Convert writes pictures (JPEG, PNG, WebP, AVIF, GIF, ICO, JPEG XL, SVG
and camera RAW in), sound (MP3, AAC, FLAC, WAV, AIFF, OGG, Opus in), video (MP4, sound only, an
animated GIF, a frame as a picture), documents (Markdown, HTML and text to PDF and DOCX; DOCX,
ODT and EPUB to PDF, text, Markdown and HTML; pictures into one PDF, PDF pages to pictures), tables (CSV, TSV, XLSX, ODS, JSON, HTML, Markdown) and archives
(into ZIP, 7z or tar.zst) as other formats, next to the originals. The code is ours; for AAC and video
it uses Windows' own encoders. A middle click on a file opens a ring of the formats it can become;
<kbd>Shift</kbd>+click asks for the format's options (quality, bitrate and so on) and can keep them
as the defaults. `dashfiles convert <files> --to <format>` does the same from a terminal.

**Windows.** Optionally the default file manager: folders, <kbd>Win</kbd>+<kbd>E</kbd>, This PC
and the Recycle Bin open in dashfiles. Optionally, other apps' Open, Save and Select folder dialogs
open in dashfiles too (Settings › dashfiles and Windows), and a pin button there keeps a start folder for each
app. Pictures and videos opened in Photos or another Store app come with their folder, so its
Previous and Next work. Explorer's `/select,` and `shell:` paths work. Mica, dark mode and the
system accent colour. When a game or a render saturates the GPU, drawing moves to the CPU and back
again without a flicker. Settings has thirteen categories, and Quick setup on Home lists what gets the
most out of dashfiles, each one click away. Screen readers read the file list, the tabs, the sidebar,
the toolbar and the Open and Save window.

**Commands in the address bar.** As in Explorer: press <kbd>Ctrl</kbd>+<kbd>L</kbd>, type `cmd`,
`powershell`, `wt` or `code .` and press <kbd>Enter</kbd>. The text is first taken as a place (a
path, a drive, `%VAR%`, `shell:`); a folder or file of that name in the open folder always wins.
Only when there is no such place is the first word looked up as a program, the way the Run box does,
and started in the open folder. Nothing is started from a completion, and no administrator rights are
asked for. A switch under Settings › Appearance › Toolbar and address bar turns it off.

**Organizing.** Rules for a folder: conditions on name, extension, kind, size and age, and one action
(move, move into a folder built from a template, rename, or the Recycle Bin). A run by hand shows
every step in a preview and moves nothing before Apply, and a run can be undone. Nothing is deleted
for good and nothing is overwritten. Rules that run by themselves are off by default.

**Search.** Quick search (<kbd>Alt</kbd>+<kbd>Space</kbd>) finds apps, files and folders, browser
bookmarks and Windows' settings pages. What you open often comes first, and what you chose for the
same letters before is the first row.

**Languages.** 49 of them, following the system's display language (or pick one in Settings ›
System). The interface is written in Turkish and English; the other languages started from the Files
community's wording and are machine-translated from there on. Right-to-left names and text read right
to left (thanks to @ialhabbal); in Arabic, Hebrew and Persian the windows are mirrored too, all but
the Dock's islands, and you can choose the side yourself. Corrections are welcome:
each language is one JSON file in `crates/rf-app/locales/`.

</details>

<img alt="dashfiles showing a folder of Windows' wallpapers in grid view, one of them selected and shown in the preview pane on the right, on the HyperGlass backdrop" src="docs/readme/grid.png" width="100%">

## DirectLook

Select a file and press <kbd>Space</kbd>: video and audio with their own player, images, text and
code, the contents of archives, and a details card for everything else. Arrow keys move through the
folder while it stays open; select two files and press <kbd>Space</kbd> to compare them. Text can be
selected and copied. It runs as its own program, so a heavy video never weighs on the file
manager, and if you turn it on it works in Explorer and on the desktop too (Settings › Previews).

## Ferry

Send files and folders to dashfiles on your other computers on the same network, the way AirDrop
does: right-click › **Send with Ferry**. Off until you turn it on in Settings › Add-ons › Ferry.

<img alt="Settings › Ferry with two nearby devices, a paired Windows PC with its measured speed and a MacBook with an estimated one; a Windows notification asks whether to accept files from the MacBook, and the status bar shows a transfer at 61 percent" src="docs/readme/ferry.png" width="100%">

<sub>A drawing of Settings › Ferry with invented devices, in the app's own words and layout.</sub>

<details>
<summary><b>How Ferry works</b></summary>

- Encrypted end to end (QUIC with TLS 1.3), straight from device to device: no server, no account,
  nothing leaves your network.
- Pair your devices the way you pair Bluetooth: both show the same six-digit code. A paired device's
  files can arrive without asking; anything else is asked first, in a notification.
- You choose who can see your computer: no one, your paired devices (the default), or everyone for
  ten minutes. While Settings › Ferry is open everyone can see it, so a new device can find it.
- A transfer that breaks off goes on from where it stopped, and every file is checked before it takes
  its name. Received files are marked as downloaded, so SmartScreen asks before a program among them
  runs.
- Each device shows an estimated speed, and **Test speed** measures it both ways in a few seconds.
- The macOS app speaks the same protocol, written down in [docs/nearby-protocol.md](docs/nearby-protocol.md).
  Windows Firewall may ask about Ferry: allow it for private networks.

</details>

## HyperDownload

dashfiles' own download manager, an add-on: Settings › Add-ons › HyperDownload › **Install**. One
file over many connections at once, paused and resumed where it stopped, torrents and magnet links,
a Downloads page, and videos that play in DirectLook before they have finished. It is a separate
program ([source](https://github.com/gelenmedya/hyperdownload), MIT), downloaded only when you click
Install, checked against its SHA-256 first, and removable at any time.

## Add-ons

Settings › Add-ons has more, installed the same way. Made by us (MIT):

- **hyperdrive**: cloud folders through rclone, Google Drive, OneDrive, Dropbox and the rest
  ([source](https://github.com/gelenmedya/hyperdrive)).
- **hypersnip**: screen snips you mark up before you copy them (arrows, shapes, text, numbers, blur,
  spotlight, crop) and short GIFs ([source](https://github.com/gelenmedya/hypersnip)).
- **HyperTask**: a task manager whose window never hangs, which the Dock can open instead of
  Windows' Task Manager ([source](https://github.com/gelenmedya/hypertask)).
- **RustyEQ**: a tone control for all of Windows, with bass, treble, width and a parametric curve
  ([source](https://github.com/gelenmedya/rustyeq)).
- **inalterm**: a GPU terminal for Windows, experimental ([source](https://github.com/gelenmedya/inalterm)).

Add-ons from the community are listed beside them, each marked Community, with its source. The page
is a store: a list whose rows open for details, with a Themes part that installs a colour theme and
applies it.

## On Windows: HyperGlass (GPU only), the Dock and the desktop

Off by default, each with its own switch. The Dock and the desktop are no longer experimental; the shell
mode, below, still is. Please report what you find. In three of the four ways to run dashfiles (Settings › dashfiles and Windows ›
How dashfiles runs) Explorer keeps running underneath and nothing of Windows is removed or replaced on disk. The
fourth, dashfiles as the Windows shell (experimental), starts no Explorer at sign-in; a small guard gives Explorer
back if something goes wrong, and uninstalling puts everything back.

<img alt="A desktop with the dashfiles Dock at the bottom (three islands: Start and search, the pinned and running apps, the tray and the clock), the Dock's Start panel open on the left with pinned apps and recent files, HyperSearch in the middle with the apps found for adobe, and the control centre on the right with Wi-Fi, Bluetooth, Ethernet, the song playing, volume and brightness" src="docs/readme/shell.png" width="100%">

<sub>Start, HyperSearch and the control centre, put together from three screenshots of the same desktop (they don't open all at once).</sub>

<details>
<summary><b>What each part does</b></summary>

- **HyperGlass** (Settings › Appearance › Glass and transparency) is a fifth backdrop: the window's background is glass that
  bends and frosts what is behind it. GPU only: with the CPU renderer, or on a graphics card without
  Direct3D 11, Acrylic is used in its place.
- **The Dock** (Settings › Dock and desktop, one switch) puts three glass islands at the bottom of each
  monitor (or on another edge, if you like) in place of Windows' taskbar: a Start panel and search of
  its own, the running and pinned apps with window previews, the tray icons, a control
  centre and a notification panel. While it is on, a tap of the Windows key opens the Dock's Start and
  <kbd>Alt</kbd>+<kbd>Tab</kbd> opens its switcher.
  Switch the Dock off and Windows' own are back.
- **The desktop** drawn by dashfiles comes with the Dock: your wallpaper and icons, with an option
  for rounded corners.
- **Dock style** (Settings › Dock and desktop › Dock look): separate islands or one bar, and the apps can sit right beside
  Start and search.
- **HyperIsland** (Settings › Dock and desktop › Apps, off by default): a capsule rises above the middle island to
  show what just changed: the volume, the brightness, the song that started (with a seek bar), a
  headset, the charger, the keyboard language, a USB drive that is safe to remove, and long copies,
  moves and downloads with their progress.
- **Emoji panel and clipboard history.** <kbd>Win</kbd>+<kbd>.</kbd> opens our own panel of emoji,
  kaomoji and symbols, with a search in your language, in your theme and window material. In shell
  mode <kbd>Win</kbd>+<kbd>V</kbd> shows the clipboard history, with a small picture of each copied
  image. Turn them on in Settings › Keyboard and mouse › Shortcuts everywhere.
- **As the shell.** Without Explorer, <kbd>Win</kbd>+<kbd>R</kbd>, <kbd>Win</kbd>+<kbd>I</kbd> and
  <kbd>Win</kbd>+<kbd>Space</kbd> work, Windows Settings opens, and a screen snip is taken with
  <kbd>Win</kbd>+<kbd>Shift</kbd>+<kbd>S</kbd>, the control centre's button or `dashfiles --snip`; its
  notice can copy the text of the picture, read by Windows' own OCR.
- **HyperMouse** (off by default): the pointer's motion blurs, and the pointer grows
  when you shake the mouse. The motion blur was inspired by an idea from [zox](https://github.com/Tcpzox).
- **Brightness for every monitor.** Windows has a slider only for a laptop's own screen; the Dock's
  control centre has one for each monitor. External monitors are set over DDC/CI, which almost every
  desktop monitor of the last fifteen years speaks over DisplayPort, HDMI and DVI. If a monitor has
  no slider, check that DDC/CI is on in its own menu; some docks, KVM switches and adapters don't
  pass it through.

</details>

## macOS (beta)

The same file manager, drawn natively with AppKit and Liquid Glass over the same Rust core: tabs,
dual pane, every view, Quick Look on <kbd>Space</kbd>, archives as folders, bulk rename, disk usage,
the Shelf, colour tags, Git status, Connect to Server, Ferry and the same 49 languages. The Dock, the
desktop, HyperSearch and DirectLook stay on Windows for now, and HyperDownload's Mac build follows in
its own release. Apple silicon and Intel Macs with macOS 26 (Tahoe). It updates itself like the Windows app.

## Linux (beta)

The file manager on Linux, from the same code: tabs, dual pane, the views, archives as folders,
DirectLook on <kbd>Space</kbd>, search and Freedesktop icon themes, on Wayland and X11. Packages for
x86-64 are built for every release: a `.deb` (Debian, Ubuntu), an `.rpm` (Fedora, openSUSE), an
`AppImage`, and a `.tar.gz` archive on the [Releases](https://github.com/jomerventolero/dashfiles/releases) page.
The Dock, the desktop and the other shell parts are Windows only. Report bugs or feedback in
[GitHub Issues](https://github.com/jomerventolero/dashfiles/issues).

## Install

> **Download DashFiles only from this repository's [GitHub Releases](https://github.com/jomerventolero/dashfiles/releases)** and verify downloads against `SHA256SUMS.txt`.

**Windows (`x86_64`).** Download `dashfiles-win-Setup.exe` from [Releases](https://github.com/jomerventolero/dashfiles/releases)
and run it. If Windows SmartScreen says "Windows protected your PC", click **More info**, then
**Run anyway** (the binaries are currently unsigned). DashFiles installs per user with no administrator
password required and adds itself to the Start menu.

**Linux (`x86_64`).** Download one of the following from [Releases](https://github.com/jomerventolero/dashfiles/releases):
- **AppImage:** `dashfiles-<version>-x86_64.AppImage` (`chmod +x` and run)
- **Debian / Ubuntu:** `dashfiles_<version>_amd64.deb` (`sudo apt install ./dashfiles_*.deb`)
- **Fedora / openSUSE:** `dashfiles-<version>-1.x86_64.rpm` (`sudo dnf install ./dashfiles-*.rpm`)
- **Archive:** `dashfiles-v<version>-linux-x86_64.tar.gz`

<details>
<summary><b>Portable, default file manager, uninstalling</b></summary>

**Portable (Windows):** Download `dashfiles-v<version>-windows-x86_64-portable.zip` or `dashfiles-win-Portable.zip`
from the [Releases](https://github.com/jomerventolero/dashfiles/releases) page. You can run `install.ps1` inside the standalone
portable zip to install it for your user. Windows 11 is recommended; DashFiles also runs on Windows 10, where a few
Windows 11 looks (such as Mica) fall back to a plain one.

**Folders and <kbd>Win</kbd>+<kbd>E</kbd> in DashFiles:** turn on Settings › DashFiles and Windows ›
**Open folders, Win+E and File Explorer in DashFiles**. You can turn it off any time.

**Uninstall** like any app, from Windows Settings › Apps. Everything DashFiles changed goes back to
File Explorer.

**Open/Save dialogs in other apps fail or crash** after DashFiles' files were removed without an
uninstall (a virus scanner, a broken update)? Starting DashFiles again fixes it. If it no longer
starts, this PowerShell command gives every app Windows' own dialog back:

```powershell
Remove-Item -Recurse "HKCU:\Software\Classes\CLSID\{DC1C5A9C-E88A-4dde-A5A1-60F82A20AEF7}", "HKCU:\Software\Classes\CLSID\{C0B4E2F3-BA21-4773-8DBA-335EC946EB8B}"
```

**No folder opens any more** ("Windows cannot access the specified device, path, or file") after a
virus scanner removed DashFiles' files? The entry that sends folders to DashFiles is still there and
points at a program that is gone. Open PowerShell (Win+R, `powershell`) and give folders back to File
Explorer:

```powershell
Remove-Item -Recurse "HKCU:\Software\Classes\Folder\shell\open", "HKCU:\Software\Classes\Folder\shell\explore", "HKCU:\Software\Classes\dashfiles.Archive" -ErrorAction SilentlyContinue
if ((Get-ItemProperty "HKCU:\Software\Classes\Directory\shell\open\command" -ErrorAction SilentlyContinue)."(default)" -like "*dashfiles*") {
    Remove-Item -Recurse "HKCU:\Software\Classes\Directory\shell\open"
    reg delete "HKCU\Software\Classes\Directory\shell" /ve /f
}
```

</details>

<details>
<summary><b>Build from source</b></summary>

You need [Rust](https://rustup.rs) 1.100 or newer and the Visual Studio Build Tools with the
"Desktop development with C++" workload (one dependency, zstd, compiles C code).

```powershell
git clone https://github.com/jomerventolero/dashfiles
cd dashfiles
.\scripts\install.ps1            # builds, then installs for your user
.\scripts\install.ps1 -Default   # also makes it the default file manager
.\scripts\install.ps1 -Uninstall
```

`cargo run --release -p rf-app --bin dashfiles` starts it without installing. The macOS app lives in `macos/` and
`crates/rf-mac`, outside the Windows workspace.

</details>

**Questions or ideas?** Open a discussion in [GitHub Discussions](https://github.com/jomerventolero/dashfiles/discussions) or report a bug in [GitHub Issues](https://github.com/jomerventolero/dashfiles/issues).

## Under the hood

<details>
<summary><b>Keyboard</b></summary>

| Keys | Action |
|---|---|
| <kbd>Ctrl</kbd>+<kbd>T</kbd> / <kbd>Ctrl</kbd>+<kbd>W</kbd> / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>T</kbd> | New tab, close tab, reopen closed tab |
| <kbd>Ctrl</kbd>+<kbd>L</kbd> or <kbd>Alt</kbd>+<kbd>D</kbd> | Address bar |
| <kbd>Ctrl</kbd>+<kbd>F</kbd> | Search (<kbd>Enter</kbd> searches subfolders too) |
| <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> or <kbd>F1</kbd> | Command palette |
| <kbd>Ctrl</kbd>+<kbd>P</kbd> / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>A</kbd> | Find a folder you visited, find a tab |
| <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>1</kbd> … <kbd>6</kbd> | Details, grid, columns, cards, list, Photos |
| <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>D</kbd>, <kbd>F6</kbd> | Dual pane, switch pane |
| <kbd>Shift</kbd>+<kbd>F5</kbd> / <kbd>Shift</kbd>+<kbd>F6</kbd> | Copy, move to the other pane |
| <kbd>Shift</kbd>+<kbd>F2</kbd> | Compare the two panes |
| <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>D</kbd> | Duplicate |
| <kbd>Alt</kbd>+<kbd>P</kbd>, <kbd>Ctrl</kbd>+<kbd>B</kbd> | Preview pane, sidebar |
| <kbd>Space</kbd> | DirectLook |
| <kbd>F2</kbd> | Rename (bulk rename with several items selected) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> / <kbd>Ctrl</kbd>+<kbd>Y</kbd> | Undo, redo |
| <kbd>Ctrl</kbd>+<kbd>H</kbd> | Show hidden items |

Every shortcut can be changed in Settings › Keyboard and mouse: click a command, then press the new keys.

</details>

<details>
<summary><b>Project layout</b></summary>

| Crate | What it holds |
|---|---|
| `crates/rf-app` | The Windows interface, and its two programs: `dashfiles` and `directlook` (`src/look/`) |
| `crates/rf-win` | Windows and shell integration, the file operation engine |
| `crates/rf-core` | The model shared by both platforms: locations, history, entries, formats |
| `crates/rf-archive` | Archive operations: browse, extract, create, edit |
| `crates/rf-nearby` | Ferry, shared with the macOS app |
| `crates/rf-convert` | The converter's core: what turns into what, and the writing |
| `crates/rf-launcher` | The small `dashfiles.exe` the installer puts next to the app |
| `crates/rf-linux` | The Linux port, work in progress |
| `crates/rf-player` | DirectLook's video and audio player |
| `crates/rustdecoder` | Our own video engine, work in progress: MP4/MOV and MKV/WebM; H.264, HEVC, VP9 and AV1 decoded on the graphics card through D3D11 Video, bit-exact with ffmpeg / dav1d in its tests; ProRes and DNxHR on the CPU; audio and A/V sync ([design](docs/design/rustdecoder.md)) |
| `macos/`, `crates/rf-mac` | The macOS app (AppKit) and its bridge to the Rust core |

The Windows interface is built with [GPUI](https://gpui.rs), the framework behind the Zed editor. It
is used through our own fork; what the fork adds is in its FORK.md:
[gelenmedya/rf-gpui](https://github.com/gelenmedya/rf-gpui).

</details>

<details>
<summary><b>Environment variables</b></summary>

| Variable | Effect |
|---|---|
| `DASHFILES_RENDERER` = `gpu`, `cpu` or `auto` | Force where the window is drawn |
| `DASHFILES_CONFIG_DIR` = folder | Keep settings in another folder (portable use) |
| `DASHFILES_MULTI_INSTANCE=1` | Allow several copies at once (tests) |
| `GPUI_FRAME_LOG` = file | Log frame times to that file |
| `DASHFILES_LOOK_TRACE=1` | Log DirectLook's timings to stderr |
| `DASHFILES_MUTE=1` | DirectLook plays without sound (tests) |

Settings are stored in `%APPDATA%\dashfiles\settings.toml`, DirectLook's in `directlook.toml` next
to it.

</details>

## Thanks

DashFiles stands on other people's work, and builds on great open-source tools.

[Files](https://github.com/files-community/Files) showed what a modern file manager for Windows can
be. Its feature set, settings, layout, and approach to replacing Explorer as the default file manager
shaped DashFiles. Thank you to the Files community.

[GPUI](https://gpui.rs), the UI framework of the [Zed](https://github.com/zed-industries/zed) editor,
draws every pixel of DashFiles on Windows on the GPU and makes a window this fast possible. Thank you
to the Zed team for building it and sharing it, and to [Longbridge](https://github.com/longbridge)
for the components used in earlier versions.

DirectLook follows the idea of macOS Quick Look, and [QuickLook](https://github.com/QL-Win/QuickLook)
by Paddy Xu, which brought it to Windows first. rarchive learned the RAR format from the UnRAR source
by Alexander Roshal.

Built with [windows-rs](https://github.com/microsoft/windows-rs), [Velopack](https://velopack.io)
(install and updates), [Lucide](https://lucide.dev) icons, [zip](https://github.com/zip-rs/zip2),
[sevenz-rust2](https://github.com/hasenbanck/sevenz-rust), [tar](https://github.com/alexcrichton/tar-rs),
[notify](https://github.com/notify-rs/notify) and many more crates. The pictures use
[Bricolage Grotesque](https://github.com/ateliertriay/bricolage) by Atelier Triay,
[Instrument Sans](https://fonts.google.com/specimen/Instrument+Sans) and
[Doto](https://fonts.google.com/specimen/Doto). The built-in interface font Inal Sans is
[Cal Sans UI](https://github.com/calcom/sans-ui) by Mark Davis, renamed and hinted (SIL OFL 1.1, in
`crates/rf-app/assets/fonts`).

## License

DashFiles is released under the [MIT License](LICENSE). The GPUI fork keeps Zed's Apache-2.0 license in its own repository.
DashFiles has no telemetry; see the [privacy policy](PRIVACY.md) for the optional connections it can make.
