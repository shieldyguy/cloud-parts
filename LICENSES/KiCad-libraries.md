### KiCad Libraries License

The KiCad libraries are licensed under the [Creative Commons CC-BY-SA 4.0 License](https://creativecommons.org/licenses/by-sa/4.0/legalcode), with the following exception:

---------

_To the extent that the creation of electronic designs that use 'Licensed Material' can be considered to be 'Adapted Material', then the copyright holder waives article 3 of the license with respect to these designs and any generated files which use data provided as part of the 'Licensed Material'._

---------

You can read more about KiCad library licensing [here](http://kicad.org/libraries/license).

**What does this mean?**

KiCad libraries are licensed in such a way to ensure free use of library data for commercial, closed, and non-commercial projects without restriction. KiCad does not wish to exert any control over designs produced using the library data, or force users to reveal proprietary information contained in their designs. Neither do we wish to force users to attribute the KiCad libraries _within their design_.

Use of the library data in a project does not (by itself) require that the design or any files generated from the design are licensed under the CC-BY-SA 4.0 License. You are free to use the library data in your own projects without the obligation to share your project files under this or any other license agreement.

However, if you wish to redistribute the KiCad libraries, or parts thereof (including in modified form) as a collection then the exception above does not apply. Redistributed library collections must be shared under the same license agreement. Under these circumstances, the libraries must also retain attribution information, including the license documents which are distributed with the library files.

----------------------

**Warranty**

The KiCad libraries are provided in the hope that they will be useful, but are provided without warranty of any kind, express or implied.

The KiCad libraries are compiled by the KiCad community - if you find an error in the library data, please help the community and contribute a fix!

---------

### In cloud-parts

Except as the next paragraph says, the files under `kicad/` are a subset of
the KiCad libraries (kicad-symbols,
kicad-footprints, kicad-packages3D at the commits in `kicad.lock.json`),
distributed under the licence above. Attribution: KiCad Libraries,
https://gitlab.com/kicad/libraries, CC-BY-SA 4.0 with exception, (c) the
KiCad library contributors. Changes: only the items the listed parts use;
each symbol library's per-symbol files joined into one `.kicad_sym` file;
footprint 3D model paths changed to `${CLOUD_PARTS}/kicad/3dmodels/`; library
tables added.

Not from the KiCad libraries, and under Apache-2.0 (`LICENSE`): the 3D models
listed in `LICENSES/models-Apache-2.0.txt` and the `cloud_parts` symbol and
footprint libraries. A `cloud_parts` footprint adapted from a KiCad footprint
stays under the licence above.
