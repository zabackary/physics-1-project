{
  description = "Flake containing devshell for manim";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs?ref=nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs =
    {
      self,
      nixpkgs,
      flake-utils,
      ...
    }@inputs:
    flake-utils.lib.eachDefaultSystem (
      system:
      let
        pkgs = import nixpkgs {
          inherit system;
        };
        tex = pkgs.texlive.combine {
          inherit (pkgs.texlive)
            scheme-medium
            standalone
            preview
            siunitx
            ;
        };
      in
      {
        devShells.default = pkgs.mkShell {
          name = "manim-devshell";
          buildInputs = with pkgs; [
            pkgs.python3
            pkgs.python3Packages.pip
            pkgs.python3Packages.virtualenv
            ffmpeg
            # cairo
            # pango
            # gdk-pixbuf
            # libffi
            # libxml2
            # libxslt
            tex
            manim
            sox
          ];
          shellHook = ''
            export PYTHONPATH="${toString pkgs.python3Packages.pip}/lib/python3.*/site-packages:$PYTHONPATH"

            # Create the virtual environment if it doesn't exist
            if [ ! -d ".venv" ]; then
              echo "Creating virtual environment..."
              python -m venv .venv
            fi

            # Activate the virtual environment
            source .venv/bin/activate

            # Point pip to the correct dynamic libraries on NixOS
            export LD_LIBRARY_PATH="${pkgs.stdenv.cc.cc.lib}/lib:${pkgs.zlib}/lib:$LD_LIBRARY_PATH"

            # Optional: Automatically upgrade pip and install dependencies
            # pip install --upgrade pip
            pip install -r requirements.txt

            echo "Python development environment loaded!"
          '';
        };
      }
    );
}
