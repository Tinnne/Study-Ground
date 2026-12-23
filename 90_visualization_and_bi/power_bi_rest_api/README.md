# Power BI REST API

- Source: [Power BI REST API](https://learn.microsoft.com/en-us/rest/api/power-bi/)
- Status: done

## Progress

- [x] Prototype (`proto/`)
- [x] Frontend & token generator (`src/`)

## Key takeaways

- RLS roles are data-driven, not hardcoded: in `src/users.csv` every **column name is an
  RLS role** and the **values in that column are the users**. The UI has two dependent
  dropdowns (RLS level → user), and the token generator validates membership before
  minting a token for exactly that role.
- Embed tokens are minted per dropdown selection with the user's RLS identity, so each
  viewer only ever sees rows their roles allow.

## See also

- [D3.js](../d3_js/README.md)
- [The Data Warehouse Toolkit](../../50_data_engineering/warehousing/the_data_warehouse_toolkit/README.md)
