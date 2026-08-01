import kagglehub, glob
import pandas as pd
import great_expectations as gx




# --- Data Source Extraction --- #
# %%
# Downloading dataset from source
path = kagglehub.dataset_download(
    handle="igormerlinicomposer/online-casino-games-dataset-1-2m-records",
    output_dir="dataset"
    )

# %%
csv_files = glob.glob("dataset/*.csv")
df_casino_games = pd.read_csv(csv_files[0])




# --- GX Configuration --- #
# init
context = gx.get_context(mode="file")


# %%
# Data source 
data_source = context.data_sources.add_pandas(
    name="casino_games_datasource"
)


# %%
# Data asset
data_asset = data_source.add_dataframe_asset(
    name="casino_games_asset"
)


# %%
# Batch definition
batch_definition = data_asset.add_batch_definition_whole_dataframe(
    name="batch_definition"
)

batch = batch_definition.get_batch(
    batch_parameters={"dataframe": df_casino_games}
)


# %%
# Expectation Suite
suite = context.suites.add(
    gx.ExpectationSuite(
        name="casino_games_suite"
        )
)


# %%
# Expectation 
volatility_expectaction = gx.expectations.ExpectColumnDistinctValuesToContainSet(
    column="volatility",
    value_set=["Low", "Medium", "High", "Very High"]
)

date_expectation = gx.expectations.ExpectColumnValuesToNotBeNull(
    column="last_updated"
)

expectation_list = [
    volatility_expectaction,
    date_expectation
]



# %%
# Add expectations to suite
for exp in expectation_list:
    suite.add_expectation(expectation=exp)


# %%
# Validation definitions

validation_definition = gx.ValidationDefinition(
    data=batch_definition,
    suite=suite,
    name="casino_games_validation_definition"
)

validation_definition = context.validation_definitions.add(validation_definition)


# %%
# Actions

action_list = [
    gx.checkpoint.UpdateDataDocsAction(
        name="Update_all_data_docs"
    )
]


# %%
# Checkpoints
checkpoint = gx.Checkpoint(
    name="casino_games_checkpoint",
    validation_definitions=[validation_definition],
    result_format={"result_format": "COMPLETE"}
)

context.checkpoints.add(checkpoint)



# %%
# Run checkpoint
validation_result = checkpoint.run(
    batch_parameters={"dataframe": df_casino_games}
)
print(f"Validation Status: {validation_result.success}")
print(f"Validation Result: {validation_result.describe()}")

