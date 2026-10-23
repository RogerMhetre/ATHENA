using System.Collections;
using UnityEngine;
using UnityEngine.Networking;
using TMPro;

public class MentorManager : MonoBehaviour
{
    [Header("UI")]
    [SerializeField] private TMP_InputField inputField;
    [SerializeField] private TMP_Text chatText;
    [SerializeField] private TMP_Text statusText;
    [SerializeField] private UnityEngine.UI.ScrollRect chatScrollRect;

    [Header("Backend")]
    [SerializeField] private string mentorUrl = "http://127.0.0.1:8000/mentor/chat";

    [System.Serializable]
    public class MentorRequest
    {
        public string message;
    }

    [System.Serializable]
    public class MentorResponse
    {
        public string response;
    }

    public void SendMessageToMentor()
    {
        string message = inputField.text.Trim();

        if (string.IsNullOrEmpty(message))
            return;

        chatText.text += "\n\nYOU: " + message;

        inputField.text = "";
        statusText.text = "ATHENA IS THINKING...";

        StartCoroutine(SendRequest(message));
    }

    private IEnumerator SendRequest(string message)
    {
        MentorRequest requestData = new MentorRequest
        {
            message = message
        };

        string json = JsonUtility.ToJson(requestData);

        using (UnityWebRequest request = new UnityWebRequest(mentorUrl, "POST"))
        {
            byte[] bodyRaw = System.Text.Encoding.UTF8.GetBytes(json);

            request.uploadHandler = new UploadHandlerRaw(bodyRaw);
            request.downloadHandler = new DownloadHandlerBuffer();

            request.SetRequestHeader("Content-Type", "application/json");

            yield return request.SendWebRequest();

            if (request.result == UnityWebRequest.Result.Success)
            {
                MentorResponse responseData =
                    JsonUtility.FromJson<MentorResponse>(request.downloadHandler.text);

                chatText.text += "\n\nATHENA: " + responseData.response;

                Canvas.ForceUpdateCanvases();
                chatScrollRect.verticalNormalizedPosition = 0f;

                statusText.text = "READY";
            }
            else
            {
                chatText.text += "\n\nATHENA: Connection error.";
                statusText.text = "ERROR";

                Debug.LogError("Mentor request failed: " + request.error);
            }
        }
    }
}