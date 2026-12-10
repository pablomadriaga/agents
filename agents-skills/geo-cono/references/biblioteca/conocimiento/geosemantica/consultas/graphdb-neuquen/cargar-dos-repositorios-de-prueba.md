# Cargar dos repositorios de prueba

[GraphDB con los cursos de agua de Neuquén](../../../../../vigente/references/graphdb-neuquen.md)


Creá dos repositorios dedicados, uno con reglas `empty` y otro con `rdfsplus-optimized`. Importá el mismo TriG en ambos desde **Import** en Workbench y conservá los grafos nombrados del archivo. También podés crearlos por REST con [la configuración explícita](../../../../../../examples/graphdb-neuquen/repositorio-explicito.ttl) y [la configuración con inferencias](../../../../../../examples/graphdb-neuquen/repositorio-inferido.ttl). [Inferencias en GraphDB](https://graphdb.ontotext.com/documentation/10.8/inference.html) · [Administración REST](https://graphdb.ontotext.com/documentation/11.4/manage-repos-with-restapi.html).

Ejecutá este ejemplo PowerShell desde `examples/graphdb-neuquen`. Ajustá `$base` al puerto de tu instancia de prueba en ejecución. Los nombres de repositorio deben estar disponibles para creación.

```powershell
$base = 'http://127.0.0.1:7200'
foreach ($modo in @('explicito', 'inferido')) {
    $repo = "$base/repositories/geo-cono-neuquen-$modo"
    curl.exe --fail-with-body -sS -F "config=@repositorio-$modo.ttl" "$base/rest/repositories"
    if ($LASTEXITCODE -ne 0) { throw "Falló la creación de $modo" }
    curl.exe --fail-with-body -sS -H 'Content-Type: application/trig' --data-binary '@neuquen.trig' "$repo/statements"
    if ($LASTEXITCODE -ne 0) { throw "Falló la importación de $modo" }
}
```

---

[Mapa](../../../../../MAPA.md) · doc.9dd20d6639c6e3
