# --------------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See License.txt in the project root for license information.
# --------------------------------------------------------------------------------------------

from azure.cli.testsdk import ScenarioTest, ResourceGroupPreparer
from azure.cli.testsdk.scenario_tests import AllowLargeResponse


class CosmosdbRetentionLockScenarioTest(ScenarioTest):

    @AllowLargeResponse()
    @ResourceGroupPreparer(name_prefix='cli_test_cosmosdb_retention_lock', location='centraluseuap')
    def test_cosmosdb_retention_lock(self):
        self.kwargs.update({
            'acc': self.create_random_name(prefix='retention-lock-', length=25),
            'create_timestamp': '2030-01-01T00:00:00Z',
            'update_timestamp': '2030-06-01T00:00:00Z',
        })

        self.cmd(
            'cosmosdb create -n {acc} -g {rg} '
            '--backup-policy-type Continuous',
            checks=[
                self.check('backupPolicy.type', 'Continuous'),
            ])

        self.cmd(
            'cosmosdb update -n {acc} -g {rg} '
            '--retention-lock-until {create_timestamp}',
            checks=[
                self.check('backupPolicy.backupRetentionLockExpirationTimestamp', '{create_timestamp}'),
            ])
        self.cmd('cosmosdb show -n {acc} -g {rg}', checks=[
            self.check('backupPolicy.backupRetentionLockExpirationTimestamp', '{create_timestamp}'),
        ])

        self.cmd(
            'cosmosdb update -n {acc} -g {rg} '
            '--retention-lock-until {update_timestamp}',
            checks=[
                self.check('backupPolicy.backupRetentionLockExpirationTimestamp', '{update_timestamp}'),
            ])

        self.cmd('cosmosdb update -n {acc} -g {rg} --tags retention-lock=preserved')
        self.cmd('cosmosdb show -n {acc} -g {rg}', checks=[
            self.check('backupPolicy.backupRetentionLockExpirationTimestamp', '{update_timestamp}'),
        ])
