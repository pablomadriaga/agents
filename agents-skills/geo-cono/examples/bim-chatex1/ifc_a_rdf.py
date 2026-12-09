"""Proyecta el inventario didáctico de chatex1 a un grafo RDF por revisión."""

import argparse
import hashlib
from pathlib import Path

import ifcopenshell
from rdflib import Dataset, Literal, Namespace, URIRef
from rdflib.namespace import PROV, RDF, RDFS


BIM = Namespace("urn:geo-cono:bim:vocab:")
BOT = Namespace("https://w3id.org/bot#")
CLASES = {
    "IfcBuilding": BOT.Building,
    "IfcBuildingStorey": BOT.Storey,
    "IfcSpace": BOT.Space,
    "IfcDoor": BOT.Element,
    "IfcWindow": BOT.Element,
    "IfcWindowType": None,
}
DESCOMPOSICION = {
    ("IfcBuilding", "IfcBuildingStorey"): BOT.hasStorey,
    ("IfcBuildingStorey", "IfcSpace"): BIM.contieneEspacio,
    ("IfcSpace", "IfcSpace"): BIM.contieneEspacio,
}
RELACIONES = {
    "IfcRelContainedInSpatialStructure": BIM.contencionPrincipal,
    "IfcRelReferencedInSpatialStructure": BIM.referenciaEspacial,
}


def proyectar(archivo: Path, revision: URIRef) -> Dataset:
    contenido = archivo.read_bytes()
    modelo = ifcopenshell.file.from_string(contenido.decode("utf-8"))
    entidades = modelo.by_type("IfcRoot")
    identificadores = {entidad.GlobalId for entidad in entidades}
    if None in identificadores or "" in identificadores or len(identificadores) != len(entidades):
        raise ValueError("GlobalId faltante o repetido en el intercambio IFC")

    dataset = Dataset()
    dataset.bind("bim", BIM)
    dataset.bind("bot", BOT)
    dataset.bind("rev", Namespace(f"{revision}:ifc:"))
    grafo = dataset.graph(revision)
    origen = URIRef(f"{revision}:archivo")
    grafo.add((revision, PROV.wasDerivedFrom, origen))
    grafo.add((origen, RDF.type, PROV.Entity))
    grafo.add((origen, RDFS.label, Literal(archivo.name)))
    grafo.add((origen, BIM.sha256, Literal(hashlib.sha256(contenido).hexdigest())))
    grafo.add((origen, BIM.esquemaIfc, Literal(modelo.schema_identifier)))

    def iri(entidad):
        return URIRef(f"{revision}:ifc:{entidad.GlobalId}")

    for entidad in entidades:
        clase = entidad.is_a()
        if clase not in CLASES:
            continue
        nodo = iri(entidad)
        if CLASES[clase] is not None:
            grafo.add((nodo, RDF.type, CLASES[clase]))
        grafo.add((nodo, BIM.claseIfc, Literal(clase)))
        grafo.add((nodo, BIM.globalId, Literal(entidad.GlobalId)))
        if entidad.Name:
            grafo.add((nodo, RDFS.label, Literal(entidad.Name)))

    for relacion in modelo.by_type("IfcRelAggregates"):
        padre = relacion.RelatingObject
        for hijo in relacion.RelatedObjects:
            predicado = DESCOMPOSICION.get((padre.is_a(), hijo.is_a()))
            if predicado is not None:
                grafo.add((iri(padre), predicado, iri(hijo)))

    for clase, predicado in RELACIONES.items():
        for relacion in modelo.by_type(clase):
            contenedor = relacion.RelatingStructure
            if contenedor.is_a() not in CLASES:
                continue
            for elemento in relacion.RelatedElements:
                if elemento.is_a() not in {"IfcDoor", "IfcWindow"}:
                    continue
                grafo.add((iri(elemento), predicado, iri(relacion)))
                grafo.add((iri(relacion), BIM.contenedor, iri(contenedor)))
                grafo.add((iri(relacion), BIM.claseIfc, Literal(clase)))
                grafo.add((iri(relacion), BIM.globalId, Literal(relacion.GlobalId)))

    return dataset


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path)
    parser.add_argument("salida", type=Path)
    parser.add_argument("--revision", default="urn:geo-cono:bim:chatex1:arquitectura:r01")
    args = parser.parse_args()
    proyectar(args.archivo, URIRef(args.revision)).serialize(args.salida, format="trig")
