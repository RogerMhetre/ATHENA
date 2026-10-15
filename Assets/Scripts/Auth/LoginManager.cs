using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.Networking;

public class LoginManager : MonoBehaviour
{
    [SerializeField] private TMP_InputField usernameInput;
    [SerializeField] private TMP_InputField passwordInput;

    private string loginUrl = "http://127.0.0.1:8000/auth/login";

    public void Login()
    {
        StartCoroutine(LoginRequest());
    }

    private IEnumerator LoginRequest()
    {
        string username = usernameInput.text;
        string password = passwordInput.text;

        LoginRequestData loginData = new LoginRequestData
        {
            username = username,
            password = password
        };

        string json = JsonUtility.ToJson(loginData);

        using (UnityWebRequest request = new UnityWebRequest(loginUrl, "POST"))
        {
            byte[] bodyRaw = System.Text.Encoding.UTF8.GetBytes(json);

            request.uploadHandler = new UploadHandlerRaw(bodyRaw);
            request.downloadHandler = new DownloadHandlerBuffer();

            request.SetRequestHeader("Content-Type", "application/json");

            yield return request.SendWebRequest();

            if (request.result == UnityWebRequest.Result.Success)
            {
                Debug.Log("LOGIN SUCCESS!!");
                Debug.Log(request.downloadHandler.text);
            }
            else
            {
                Debug.LogError("LOGIN FAILED: " + request.error);
                Debug.LogError(request.downloadHandler.text);
            }
        }
    }

    [System.Serializable]
    private class LoginRequestData
    {
        public string username;
        public string password;
    }
}