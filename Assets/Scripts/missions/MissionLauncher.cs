using UnityEngine;
using System.Diagnostics;
using System.IO;
using System.Collections;
using UnityEngine.SceneManagement;

public class MissionLauncher : MonoBehaviour
{
    [Header("Python Settings")]
    public string pythonPath =
        @"C:\Users\piyus\AppData\Local\Programs\Python\Python313\python.exe";

    [Header("Mission Files")]
    public string missionFolder =
        @"P:\Editor\aniamtion\ATHENA-GITHUB\PythonMissions";

    public void LaunchVirusMission()
    {
        LaunchMission("m1_virus.py", "Ch2_scene5");
    }

    public void LaunchWormMission()
    {
        LaunchMission("m2_worms.py", "Scene3.1");
    }

    public void LaunchTrojanMission()
    {
        LaunchMission("m3_trojan.py");
    }

    public void LaunchPhishingMission()
    {
        LaunchMission("m4_phishing.py", "Scene3.3a");
    }

    public void LaunchTailgatingMission()
    {
        LaunchMission("m5_tailgaiting.py","Scene3.3b");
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

    private void LaunchMission(
        string fileName,
        string nextSceneName = null)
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
            ProcessStartInfo info = new ProcessStartInfo
            {
                FileName = pythonPath,
                Arguments = "\"" + scriptPath + "\"",
                WorkingDirectory = missionFolder,
                UseShellExecute = false,
                CreateNoWindow = false
            };

            Process process = Process.Start(info);

            if (process == null)
            {
                UnityEngine.Debug.LogError(
                    "Failed to start mission: " + fileName);
                return;
            }

            UnityEngine.Debug.Log("Launched mission: " + fileName);

            if (!string.IsNullOrEmpty(nextSceneName))
            {
                StartCoroutine(
                    WaitForMission(process, nextSceneName));
            }
            else
            {
                process.Dispose();
            }
        }
        catch (System.Exception e)
        {
            UnityEngine.Debug.LogError(
                "Could not launch mission: " + e.Message);
        }
    }

    private IEnumerator WaitForMission(
        Process process,
        string nextSceneName)
    {
        while (true)
        {
            bool hasExited;

            try
            {
                hasExited = process.HasExited;
            }
            catch (System.Exception e)
            {
                UnityEngine.Debug.LogError(
                    "Could not check mission process: " + e.Message);
                process.Dispose();
                yield break;
            }

            if (hasExited)
                break;

            yield return new WaitForSecondsRealtime(0.5f);
        }

        process.Dispose();

        UnityEngine.Debug.Log(
            "Mission closed. Loading scene: " + nextSceneName);

        if (Application.CanStreamedLevelBeLoaded(nextSceneName))
        {
            SceneManager.LoadScene(nextSceneName);
        }
        else
        {
            UnityEngine.Debug.LogError(
                "Scene '" + nextSceneName +
                "' cannot be loaded. Check its exact name in Build Profiles.");
        }
    }
}
