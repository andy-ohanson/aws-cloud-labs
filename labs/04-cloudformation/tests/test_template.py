"""Offline checks for the portfolio template, using cfn-lint's intrinsic decoding."""

from pathlib import Path
import unittest

from cfnlint.decode import decode


TEMPLATE = Path(__file__).resolve().parents[1] / "templates" / "apache-lab.yaml"


class ApacheStackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stack, errors = decode(str(TEMPLATE))
        if errors:
            raise ValueError(errors)
        cls.resources = cls.stack["Resources"]

    def properties(self, name):
        return self.resources[name]["Properties"]

    def test_resource_scope(self):
        self.assertEqual(len(self.resources), 7)
        self.assertFalse(any(
            r["Type"].startswith("AWS::IAM::") or r["Type"] == "AWS::EC2::Instance"
            for r in self.resources.values()
        ))
        self.assertEqual(self.stack["Outputs"]["LoadBalancerDNS"]["Value"],
                         {"Fn::GetAtt": ["Gateway", "DNSName"]})

    def test_only_alb_accepts_public_http(self):
        http = {"IpProtocol": "tcp", "FromPort": 80, "ToPort": 80}
        self.assertEqual(self.properties("EdgeIngress")["SecurityGroupIngress"],
                         [{**http, "CidrIp": "0.0.0.0/0"}])
        self.assertEqual(self.properties("ApacheIngress")["SecurityGroupIngress"],
                         [{**http, "SourceSecurityGroupId": {"Ref": "EdgeIngress"}}])
        self.assertEqual(self.properties("Gateway")["SecurityGroups"], [{"Ref": "EdgeIngress"}])
        self.assertEqual(self.properties("ApacheTemplate")["LaunchTemplateData"]["SecurityGroupIds"],
                         [{"Ref": "ApacheIngress"}])

    def test_subnet_references(self):
        subnets = [{"Ref": "ZoneA"}, {"Ref": "ZoneB"}]
        self.assertEqual(self.properties("Gateway")["Subnets"], subnets)
        self.assertEqual(self.properties("ApacheFleet")["VPCZoneIdentifier"], subnets)
        for name in ("EdgeIngress", "ApacheIngress", "ApacheTargets"):
            self.assertEqual(self.properties(name)["VpcId"], {"Ref": "Network"})

    def test_listener_and_health_check(self):
        listener = self.properties("HttpListener")
        self.assertEqual(listener["LoadBalancerArn"], {"Ref": "Gateway"})
        self.assertEqual((listener["Protocol"], listener["Port"]), ("HTTP", 80))
        self.assertEqual(listener["DefaultActions"],
                         [{"Type": "forward", "TargetGroupArn": {"Ref": "ApacheTargets"}}])
        target = self.properties("ApacheTargets")
        self.assertEqual((target["TargetType"], target["Protocol"], target["Port"]),
                         ("instance", "HTTP", 80))
        self.assertEqual((target["HealthCheckProtocol"], target["HealthCheckPath"]), ("HTTP", "/"))
        self.assertEqual(target["Matcher"]["HttpCode"], "200")

    def test_fleet_dependencies_and_capacity(self):
        fleet = self.properties("ApacheFleet")
        self.assertEqual(self.resources["ApacheFleet"]["DependsOn"], "HttpListener")
        self.assertEqual(fleet["TargetGroupARNs"], [{"Ref": "ApacheTargets"}])
        self.assertEqual(fleet["LaunchTemplate"], {
            "LaunchTemplateId": {"Ref": "ApacheTemplate"},
            "Version": {"Fn::GetAtt": ["ApacheTemplate", "LatestVersionNumber"]},
        })
        self.assertEqual([int(fleet[k]) for k in ("MinSize", "DesiredCapacity", "MaxSize")],
                         [2, 2, 4])
        self.assertEqual((fleet["HealthCheckType"], fleet["HealthCheckGracePeriod"]), ("ELB", 300))

    def test_instance_controls(self):
        launch = self.properties("ApacheTemplate")["LaunchTemplateData"]
        self.assertNotIn("IamInstanceProfile", launch)
        self.assertNotIn("KeyName", launch)
        self.assertEqual(launch["ImageId"], {"Ref": "LinuxImage"})
        self.assertEqual(launch["MetadataOptions"]["HttpTokens"], "required")
        self.assertEqual(launch["MetadataOptions"]["HttpPutResponseHopLimit"], 1)
        root, = launch["BlockDeviceMappings"]
        self.assertEqual(root["DeviceName"], "/dev/xvda")
        self.assertIs(root["Ebs"]["Encrypted"], True)
        self.assertIs(root["Ebs"]["DeleteOnTermination"], True)

    def test_bootstrap_avoids_instance_identifiers(self):
        script = self.properties("ApacheTemplate")["LaunchTemplateData"]["UserData"]["Fn::Base64"]
        self.assertIn("dnf install -y httpd", script)
        self.assertIn("systemctl enable --now httpd", script)
        self.assertIn("/var/www/html/index.html", script)
        for value in ("169.254.169.254", "instance-id", "hostname", "metadata-token"):
            self.assertNotIn(value, script.lower())


if __name__ == "__main__":
    unittest.main()
