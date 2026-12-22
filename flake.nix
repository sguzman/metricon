{
  description = "Metricon offline fictional YouTube observatory and audiovisual pipeline";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-25.11";
  outputs = { self, nixpkgs }: let
    systems = [ "x86_64-linux" "aarch64-linux" ];
    each = f: nixpkgs.lib.genAttrs systems (system: f (import nixpkgs { inherit system; }));
    mkPython = pkgs: pkgs.python3.withPackages (ps: [ ps.cairosvg ps.numpy ps.pillow ]);
  in {
    devShells = each (pkgs: { default = pkgs.mkShell { packages = [ (mkPython pkgs) pkgs.ffmpeg pkgs.dejavu_fonts ]; METRICON_FONT_DIR = "${pkgs.dejavu_fonts}/share/fonts/truetype"; }; });
    checks = each (pkgs: let python = mkPython pkgs; in {
      observation = pkgs.runCommand "metricon-offline-media-check" {
        nativeBuildInputs = [ python pkgs.ffmpeg pkgs.dejavu_fonts ];
        METRICON_FONT_DIR = "${pkgs.dejavu_fonts}/share/fonts/truetype";
      } ''
        cp -r ${self} source
        chmod -R u+w source
        cd source
        python -m unittest -v
        python metricon.py fixture > fixture.json
        python metricon.py validate fixture.json
        python forecast_fixture.py > forecast-evaluation.json
        python metricon.py analyze fixture.json --as-of 2026-01-04T00:00:00Z > analysis.json
        mkdir -p episodes videos music
        for style in morning blue_hour coastal; do
          python soundscape.py "music/$style.wav" --style "$style" --seconds 24
        done
        for series in pulse breakout atlas; do
          python editorial.py fixture.json analysis.json --series "$series" > "episodes/$series.json"
          python broadcast.py fixture.json analysis.json "episodes/$series.json" "visuals-$series"
          python produce.py fixture.json analysis.json "episodes/$series.json" "videos/$series"
        done
        python living.py fixture.json analysis.json episodes/pulse.json living-pulse
        for series in breakout atlas; do
          python living_more.py fixture.json analysis.json "episodes/$series.json" "living-expanded/$series"
        done
        mkdir -p $out
        cp analysis.json forecast-evaluation.json $out/
        cp -r episodes videos music living-pulse living-expanded $out/
      '';
    });
  };
}
