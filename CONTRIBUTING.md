# Contributing

## Tell me how a print went

This is the most helpful thing you can do! Open an [I printed this](https://github.com/sarahdorich/toy-stack/issues/new?template=print-report.yml) report. Say which toy and printer it was, and whether the lid or clips were too tight, too loose or just right. Photos are great, but please leave kids' faces and names out.

## Add or change a toy

1. Read [docs/naming.md](docs/naming.md) and check the name first, then [docs/designing.md](docs/designing.md) for sizes, gaps and safety.
2. Make a folder in `toys/` and put the STLs in `parts/`.
3. Write a `toy.yml`. Copy one from another toy and change it. [Uploading a toy to Toybox](docs/toybox-upload.md) explains the listing fields.
4. Make the pictures with `python scripts/render.py toys/your-toy`, then open every one and look at it.
5. Write the README and add a row to the table in the main one.
6. Run `python scripts/check.py`.

`render.py` needs Python 3.13. Install everything with `pip install -r requirements.txt`.

`printed: true` means I printed it at home and it worked. Leave it `false` until then.

## What Toybox asks for

These toys are headed for the Toybox catalog, so they follow its [Creator Guidelines](https://toybox.com/pages/creator-guidelines). In short:

- It prints well on every Toybox with basic settings, and isn't flimsy or warped
- It holds itself up, with no supports made by the slicer
- It's family friendly, with no realistic-looking guns or weapons
- You have the right to share it
- It's unique, and more than a plain shape

## License

Designs you add are shared under [CC BY-NC 4.0](LICENSE), and scripts under [MIT](scripts/LICENSE).
