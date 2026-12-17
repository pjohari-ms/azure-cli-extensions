# --------------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See License.txt in the project root for license information.
# --------------------------------------------------------------------------------------------

from azure.cli.testsdk import ResourceGroupPreparer, ScenarioTest
from azure.cli.testsdk.scenario_tests import AllowLargeResponse


class CosmosDBEmbeddingGeneratorScenarioTest(ScenarioTest):

    @AllowLargeResponse()
    @ResourceGroupPreparer(
        name_prefix='cli_test_cosmosdb_embedding_gen',
        location='centraluseuap')
    def test_cosmosdb_embedding_generator_scenario(self):
        self.kwargs.update({
            'account': self.create_random_name('embgen', 20),
            'sub': self.get_subscription_id(),
        })

        account = self.cmd(
            'cosmosdb create -g {rg} -n {account} '
            '--backup-policy-type Continuous').get_output_in_json()
        self.kwargs['account_id'] = account['id']
        self.cmd(
            'resource update --ids {account_id} '
            '--set properties.enableAllVersionsAndDeletesChangeFeed=true '
            '--api-version 2026-09-01-preview')
        self.cmd(
            'cosmosdb update -g {rg} -n {account} '
            '--enable-embedding-generator true',
            checks=[self.check('enableEmbeddingGenerator', True)])
        self.cmd(
            'cosmosdb update -g {rg} -n {account} --tags embeddingGenerator=enabled',
            checks=[self.check('enableEmbeddingGenerator', True)])
        self.cmd(
            'cosmosdb show -g {rg} -n {account}',
            checks=[self.check('enableEmbeddingGenerator', True)])
