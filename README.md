# shotnine AltStore / SideStore source

All of shotnine's sideloadable iPhone apps in one source:

- [energiCAN](https://github.com/shotnine/energiCAN): unofficial live dashboard for Energica motorcycles
- [Vertical Video Editor](https://github.com/shotnine/vertvid): join, trim and mute videos
- [Pocketfin](https://github.com/shotnine/pocketfin): a Jellyfin-compatible media server on your iPhone
- [ScrollStitch](https://github.com/shotnine/ScrollStitch): fork of autumncry/ScrollStitch, built for sideloading
- [Unmix](https://github.com/shotnine/unmix): vocal remover with Ultimate Vocal Remover's MDX-Net models
- [Encore](https://github.com/shotnine/encore): voice memo player that sorts covers by the song being sung
- [Tandem](https://github.com/shotnine/tandem): two-pane file manager with archives, PDF tools, lossless music conversion and metadata editing
- [IPA Drop](https://github.com/shotnine/ipadrop): opens IPA files, also inside zip, 7z and rar, in BariStore
- [TelTail](https://github.com/shotnine/teltail): controls TelTail electric skateboard lights, a port of the Android app
- [QuietKeys](https://github.com/shotnine/quietkeys): private offline keyboard ported from FUTO Keyboard, with barcode and NFC scanning

Add this URL in AltStore or SideStore (Sources → +):

```
https://raw.githubusercontent.com/shotnine/altstore/main/source.json
```

`source.json` is built by `merge.py` from each app's own source. A GitHub Action runs it every hour and after each app release. To add an app, add its repo to `SOURCES` in `merge.py`.
