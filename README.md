# shotnine AltStore / SideStore source

All of shotnine's sideloadable iPhone apps in one source:

- [energiCAN](https://github.com/shotnine/energiCAN): unofficial live dashboard for Energica motorcycles
- [Vertical Video Editor](https://github.com/shotnine/vertvid): join, trim and mute videos

Add this URL in AltStore or SideStore (Sources → +):

```
https://raw.githubusercontent.com/shotnine/altstore/main/source.json
```

`source.json` is built by `merge.py` from each app's own source. A GitHub Action runs it every hour and after each app release. To add an app, add its repo to `SOURCES` in `merge.py`.
