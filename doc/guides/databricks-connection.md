# Databricks Connection Reference

## Parameters
* **Server Hostname:** `<workspace-instance>.cloud.databricks.com`
* **HTTP Path:** `/sql/1.0/warehouses/<warehouse-id>`
* **Catalog / Schema:** `<name>`

## Power Query (`M`) Starter Boilerplate
Use this wrapper when adding a new table via **Blank Query** instead of the UI wizard:

let
    Source = Databricks.Catalogs(
        pServerHostname,
        pHttpPath,
        [Catalog = pCatalog, Database = pSchema]
    ){[Name = pSchema, Kind = "Database"]}[Data],
    SqlQuery = "
        SELECT *
        FROM " & pCatalog & "." & pSchema & ".stg_spotify_streams
        WHERE spotify_track_uri IS NOT NULL
    ",
    Result = Value.NativeQuery(
        Source,
        SqlQuery,
        null,
        [EnableFolding = true]
    )
in
    Result

## Notes
*The wrapper avoids hard-coded endpoints to avoid breaking* 