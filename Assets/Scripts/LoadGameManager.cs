using UnityEngine;
using UnityEngine.Networking;
using UnityEngine.SceneManagement;
using System.Collections;

public class LoadGameManager : MonoBehaviour
{
    private string progressUrl = "http://127.0.0.1:8000/progress";

    public void LoadGame()
    {
        string token = PlayerPrefs.GetString("ATHENA_TOKEN", "");

        if (string.IsNullOrEmpty(token))
        {
            Debug.LogError("No ATHENA token found.");
            return;
        }

        StartCoroutine(LoadSavedGame(token));
    }

    private IEnumerator LoadSavedGame(string token)
    {
        using (UnityWebRequest request = UnityWebRequest.Get(progressUrl))
        {
            request.SetRequestHeader(
                "Authorization",
                "Bearer " + token
            );

            yield return request.SendWebRequest();

            if (request.result == UnityWebRequest.Result.Success)
            {
                Debug.Log("Progress loaded:");
                Debug.Log(request.downloadHandler.text);

                ProgressData data =
                    JsonUtility.FromJson<ProgressData>(
                        request.downloadHandler.text
                    );

                if (string.IsNullOrEmpty(data.current_scene))
                {
                    Debug.LogError("No saved scene found.");
                    yield break;
                }

                Debug.Log("Loading saved scene: " + data.current_scene);

                SceneManager.LoadScene(data.current_scene);
            }
            else
            {
                Debug.LogError("LOAD GAME FAILED: " + request.error);
                Debug.LogError(request.downloadHandler.text);
            }
        }
    }

    [System.Serializable]
    public class ProgressData
    {
        public int level;
        public int xp;
        public int progress;
        public string current_scene;
    }
}