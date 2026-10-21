using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.Networking;

public class LoginManager : MonoBehaviour
{
    [SerializeField] private TMP_InputField usernameInput;
    [SerializeField] private TMP_InputField passwordInput;

    [SerializeField] private GameObject loginPanel;
    [SerializeField] private GameObject registerPanel;

    [SerializeField] private SceneTransition sceneTransition;
    [SerializeField] private string nextSceneName = "Scene_01"; 

    [SerializeField] private TMP_InputField registerUsernameInput;
    [SerializeField] private TMP_InputField registerEmailInput;
    [SerializeField] private TMP_InputField registerPasswordInput;
    [SerializeField] private TMP_InputField confirmPasswordInput;

    private string loginUrl = "http://127.0.0.1:8000/auth/login";
    private string registerUrl = "http://127.0.0.1:8000/auth/register";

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

            if (request.result == UnityWebRequest.Result.Success){
                Debug.Log("LOGIN SUCCESS!!");
                Debug.Log(request.downloadHandler.text);

                sceneTransition.LoadNextScene(nextSceneName);
            }
            else{
                Debug.LogError("LOGIN FAILED: " + request.error);
                Debug.LogError(request.downloadHandler.text);
            }
        }
    }

    public void ShowRegister()
    {
        loginPanel.SetActive(false);
        registerPanel.SetActive(true);
    }

    public void ShowLogin()
    {
        registerPanel.SetActive(false);
        loginPanel.SetActive(true);
    }

    public void Register()
    {
        string username = registerUsernameInput.text;
        string email = registerEmailInput.text;
        string password = registerPasswordInput.text;
        string confirmPassword = confirmPasswordInput.text;

        if (string.IsNullOrWhiteSpace(username) ||
            string.IsNullOrWhiteSpace(email) ||
            string.IsNullOrWhiteSpace(password) ||
            string.IsNullOrWhiteSpace(confirmPassword))
        {
            Debug.LogError("Please fill in all fields.");
            return;
        }

        if (password != confirmPassword)
        {
            Debug.LogError("Passwords do not match.");
            return;
        }

        StartCoroutine(RegisterRequest(username, email, password));
    }

    private IEnumerator RegisterRequest(
        string username,
        string email,
        string password)
    {
        RegisterRequestData registerData = new RegisterRequestData
        {
            username = username,
            email = email,
            password = password
        };

        string json = JsonUtility.ToJson(registerData);

        using (UnityWebRequest request = new UnityWebRequest(registerUrl, "POST"))
        {
            byte[] bodyRaw = System.Text.Encoding.UTF8.GetBytes(json);

            request.uploadHandler = new UploadHandlerRaw(bodyRaw);
            request.downloadHandler = new DownloadHandlerBuffer();

            request.SetRequestHeader("Content-Type", "application/json");

            yield return request.SendWebRequest();

            if (request.result == UnityWebRequest.Result.Success)
            {
                Debug.Log("REGISTRATION SUCCESS!!");
                Debug.Log(request.downloadHandler.text);

                ShowLogin();
            }
            else
            {
                Debug.LogError("REGISTRATION FAILED: " + request.error);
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

    [System.Serializable]
    private class RegisterRequestData
    {
        public string username;
        public string email;
        public string password;
    }
}