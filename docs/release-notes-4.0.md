# Nauert 4.0

1 January 2027

Nauert, the quantization extension for Abjad by Joséphine Wolf Oberholtzer
and Tsz Kiu Pang, now requires Abjad 4.0 or later. Use Python 3.14 or later
and install LilyPond 2.26.0 or later separately to engrave the results.

```sh
python -m pip install "abjad==4.0" "nauert==4.0"
```

This release updates packaging, documentation and compatibility with
Abjad. The quantization algorithm is unchanged. The public export list
no longer advertises the unavailable name `__version_info__`. Read
`nauert.__version__` for the version string.

Nauert ships as a wheel and a source distribution. The Git tag is `4.0`.
If you save quantized music with `abjad.persist`, review the new keyword
arguments and return values in the
[Abjad 4.0 release notes](https://github.com/Abjad/abjad/releases/tag/4.0).

[Read the Nauert documentation](https://abjad.github.io/nauert/).
