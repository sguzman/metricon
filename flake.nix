{
  description = "Metricon offline fictional YouTube observatory and audiovisual pipeline";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-25.11";
  outputs = { self, nixpkgs }: let
    systems = [ "x86_64-linux" "aarch64-linux" ];
    each = f: nixpkgs.lib.genAttrs systems (system: f (import nixpkgs { inherit system; }));
    mkPython = pkgs: pkgs.python3.withPackages (ps: [ ps.cairosvg ]);
  in {
    devShells = each (pkgs: { default = pkgs.mkShell { packages = [ (mkPython pkgs) pkgs.ffmpeg pkgs.espeak-ng ]; }; });
    checks = each (pkgs: let python = mkPython pkgs; in {
      observation = pkgs.runCommand "metricon-offline-media-check" {
        nativeBuildInputs = [ python pkgs.ffmpeg pkgs.espeak-ng ];
      } ''
        cp -r ${self} source
        chmod -R u+w source
        cd source
        python -m unittest -v
        python metricon.py fixture > fixture.json
        python metricon.py validate fixture.json
        python metricon.py analyze fixture.json --as-of 2026-01-04T00:00:00Z > analysis.json
        mkdir -p episodes videos
        for series in pulse breakout atlas; do
          python editorial.py fixture.json analysis.json --series "$series" > "episodes/$series.json"
          python broadcast.py fixture.json analysis.json "episodes/$series.json" "visuals-$series"
          python produce.py fixture.json analysis.json "episodes/$series.json" "videos/$series"
        done
        mkdir -p $out
        cp analysis.json $out/
        cp -r episodes videos $out/
      '';
    });
  };
}
