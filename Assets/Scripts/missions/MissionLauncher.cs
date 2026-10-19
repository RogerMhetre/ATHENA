
using UnityEngine;
using System.Diagnostics;
using System.IO;

public class MissionLauncher : MonoBehaviour
{
    [Header("Python Settings")]
    public string pythonPath = @"C:\Users\piyus\AppData\Local\Programs\Python\Python313\python.exe";

    [Header("Mission Files")]
    public string missionFolder =
        @"P:\Editor\aniamtion\ATHENA-GITHUB\PythonMissions";

    public void LaunchVirusMission()
    {
        LaunchMission("m1_virus.py");
    }

    public void LaunchWormMission()
    {
        LaunchMission("m2_worms.py");
    }

    public void LaunchTrojanMission()
    {
        LaunchMission("m3_trojan.py");
    }

    public void LaunchPhishingMission()
    {
        LaunchMission("m4_phishing.py");
    }

    public void LaunchTailgatingMission()
    {
        LaunchMission("m5_tailgaiting.py");
    }

    public void LaunchShoulderSurfingMission()
    {
        LaunchMission("m6_shoulder_surfing.py");
    }

    public void LaunchPretextingMission()
    {
        LaunchMission("m7_pretexting.py");
    }

    public void LaunchBiometricsMission()
    {
        LaunchMission("biometrics_mission.py");
    }

    private void LaunchMission(string fileName)
    {
        string scriptPath = Path.Combine(missionFolder, fileName);

        if (!File.Exists(pythonPath))
        {
            UnityEngine.Debug.LogError(
                "Python executable not found: " + pythonPath);
            return;
        }

        if (!File.Exists(scriptPath))
        {
            UnityEngine.Debug.LogError(
                "Mission file not found: " + scriptPath);
            return;
        }

        try
        {
            ProcessStartInfo info = new ProcessStartInfo();
            info.FileName = pythonPath;
            info.Arguments = "\"" + scriptPath + "\"";
            info.WorkingDirectory = missionFolder;
            info.UseShellExecute = false;
            info.CreateNoWindow = true;

            Process.Start(info);

            UnityEngine.Debug.Log(
                "Launched mission: " + fileName);
        }
        catch (System.Exception e)
        {
            UnityEngine.Debug.LogError(
                "Could not launch mission: " + e.Message);
        }
    }
}
