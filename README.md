# Cymbal Insurance claims assistant

A Google ADK agent for looking up policies and knowledge-base articles in a
staged AlloyDB database. The agent loads two tools from MCP Toolbox for
Databases using the Python Toolbox SDK.

| Tool | What it does |
| --- | --- |
| `find_similar_customer_records` | Embeds a text query with `text-embedding-005` and ranks stored abstracts by cosine similarity. |
| `get_record_by_id` | Retrieves a policy or article by its exact record ID. |

Both tools use parameterized SELECT queries. `tools.yaml` holds the Toolbox
configuration, and `multi_tool_agent/agent.py` defines the ADK agent.

## Prepare the database

Use your own staging project with the AlloyDB and Vertex AI APIs enabled.
Follow the database setup in the [Google Skills exercise](https://www.skills.google/focuses/165333?parent=catalog)
to create and populate `customer_records_data` with fictional records.

The SQL expects `id`, `type`, `number`, `country`, `date`, `title`, `abstract`,
`kind`, `num_claims`, `filename`, and `abstract_embeddings`. Enable `vector` and
`google_ml_integration` on AlloyDB and populate `abstract_embeddings` as
`vector(768)` using the same `text-embedding-005` model as the search tool.
Use a database account with SELECT access to the table and permission to call
the embedding function. The AlloyDB instance also needs permission to invoke
the embedding model.

## Start Toolbox

Install [MCP Toolbox for Databases v1.15.0](https://github.com/googleapis/mcp-toolbox/releases/tag/v1.15.0)
and put its `toolbox` binary on your PATH. Run Toolbox where it can reach the
instance, including its VPC if using a private IP. The identity used by the
AlloyDB connector needs the AlloyDB Client and Service Usage Consumer roles.
See the [AlloyDB source reference](https://mcp-toolbox.dev/v1.15.0/integrations/alloydb/source/).

From the repository root, set these values for your own staging database.
Enter the database password when prompted.

```sh
gcloud auth application-default login
export ALLOYDB_PROJECT=your-demo-project-id
export ALLOYDB_REGION=us-central1
export ALLOYDB_CLUSTER=your-cluster
export ALLOYDB_INSTANCE=your-instance
export ALLOYDB_DATABASE=your-database
export ALLOYDB_USER=your-readonly-user
export ALLOYDB_IP_TYPE=private

printf 'AlloyDB password: '
read -rs ALLOYDB_PASSWORD
printf '\n'
export ALLOYDB_PASSWORD
toolbox --config tools.yaml --address 127.0.0.1 --port 8080
```

## Run the agent

In a second terminal at the repository root, use Python 3.11 or later and
a Google Cloud project with access to Gemini 3.8 Flash.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

export GOOGLE_GENAI_USE_ENTERPRISE=true
export GOOGLE_CLOUD_PROJECT=your-demo-project-id
export GOOGLE_CLOUD_LOCATION=global
export SECURE_API_URL=http://127.0.0.1:8080

adk run multi_tool_agent
```

Ask for three records related to residential water damage to try semantic
search. Then ask for one of the returned IDs to try exact lookup.

See [Toolbox configuration](https://mcp-toolbox.dev/v1.15.0/documentation/configuration/)
for the environment variable and toolset syntax.
