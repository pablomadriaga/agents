# 4. Preservar evidencia recuperable

[Workflow para observatorios de fuentes cambiantes](../../../../knowledge-core/reference/workflow-fuentes-cambiantes.md)


Usá **Heritrix** para cosecha archivística, **Browsertrix Crawler** para capturas con navegador y **ArchiveBox** para colecciones de alcance acotado. Combiná **archivos web selectivos**, **archivo web por acontecimientos** y **coherencia temporal de mementos compuestos**. Preservá capturas web en **WARC 1.1 (ISO 28500)** cuando corresponda, registrá **SHA-256 (FIPS 180-4)** para identificar y verificar bytes y usá **Memento (RFC 7089)** para consultar representaciones fechadas donde exista un archivo compatible.

Registrá procedencia con **W3C PROV**. Entregá un manifiesto con ID de observación, fuente, alcance, fecha, huella, localizador, dependencias y política de acceso y retención. Mantené una observación por intento y vinculá representaciones idénticas al contenido que comparten cuando el alcance de retención lo permita. [Heritrix, Internet Archive](https://github.com/internetarchive/heritrix3) · [Modelo W3C PROV](https://www.w3.org/TR/prov-dm/)

---

[Mapa](../../../../MAPA.md) · doc.689964b368492d
