# --------------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See License.txt in the project root for license information.
# --------------------------------------------------------------------------------------------

from azure.cli.testsdk import ScenarioTest, ResourceGroupPreparer
from azure.cli.testsdk.scenario_tests import AllowLargeResponse


class CosmosdbPerPartitionAutomaticFailoverScenarioTest(ScenarioTest):

    @AllowLargeResponse()
    @ResourceGroupPreparer(name_prefix='cli_test_cosmosdb_ppaf', location='southcentralus')
    def test_cosmosdb_per_partition_automatic_failover(self):
        self.kwargs.update({
            'acc': self.create_random_name(prefix='ppaf-test-', length=20)
        })

        self.cmd(
            'cosmosdb create -n {acc} -g {rg} '
            '--locations regionName=southcentralus failoverPriority=0 '
            '--locations regionName=eastus failoverPriority=1')
        self.cmd('cosmosdb update -n {acc} -g {rg} --enable-ppaf true')
        self.cmd('cosmosdb show -n {acc} -g {rg}', checks=[
            self.check('perPartitionAutomaticFailoverEnabled', True),
        ])

        self.cmd('cosmosdb update -n {acc} -g {rg} --tags ppaf=preserved')
        self.cmd('cosmosdb show -n {acc} -g {rg}', checks=[
            self.check('perPartitionAutomaticFailoverEnabled', True),
        ])

        self.cmd('cosmosdb update -n {acc} -g {rg} --enable-ppaf false')
        self.cmd('cosmosdb show -n {acc} -g {rg}', checks=[
            self.check('perPartitionAutomaticFailoverEnabled', False),
        ])
