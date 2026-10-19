using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class Scene2DialogueManager : MonoBehaviour
{
    public TextMeshProUGUI dialogueText;

    public SceneTransition sceneTransition;

    public GameObject mainNormal;
    public GameObject mainTalking;

    public GameObject friendNormal;
    public GameObject friendTalking;
    public GameObject teacher;

    private int dialogueIndex = 0;

    string[] dialogues =
    {
        "Raj : Ahh!!! Where is this guy? Must be late as usual.",
        "Friend : Hey bro! Sorry I'm late.",
        "Raj :Ahh its okayyy!! Tell me did ur scholarship got approved?",
        "Friend : Scholaarshipppp?? Umm Nahhh broo It takes alot of time to get approved.",
        "Raj : Heinnnnn??? Mine just got approved in the morning.",
        "Friend :You must be lucky thennn… Now give me party in the Cantenn.",
        "Raj :Ahh!! Shutuppp",
        "Teacher arrives and the lecture continues "
    };

    void Start()
    {
        UpdateDialogue();
    }

    void UpdateDialogue()
    {
        dialogueText.text = dialogues[dialogueIndex];

        // Hide all characters first
        mainNormal.SetActive(false);
        mainTalking.SetActive(false);
        friendNormal.SetActive(false);
        friendTalking.SetActive(false);
        teacher.SetActive(false);

        // Dialogue 1
        if (dialogueIndex == 0)
        {
            mainNormal.SetActive(true);
            return;
        }

        // Dialogue 2
        if (dialogueIndex == 1)
        {
            mainNormal.SetActive(true);
            friendNormal.SetActive(true);
            return;
        }

        // Dialogues 3 to 7
        if (dialogueIndex >= 2 && dialogueIndex <= 6)
        {
            mainTalking.SetActive(true);
            friendTalking.SetActive(true);
            return;
        }

        // Dialogue 8
        if (dialogueIndex == 7)
        {
            teacher.SetActive(true);
        }
    }

    void Update()
    {
        // E KEY - FORWARD
        if (Input.GetKeyDown(KeyCode.E))
        {
            NextDialogue();
        }

        // Q KEY - BACKWARD
        if (Input.GetKeyDown(KeyCode.Q))
        {
            PreviousDialogue();
        }
    }

    void NextDialogue()
    {
        if (dialogueIndex < dialogues.Length - 1)
        {
            dialogueIndex++;
            UpdateDialogue();
        }
        else
        {
            sceneTransition.LoadNextScene("Scene_03_Bedroom");
        }
    }

    void PreviousDialogue()
    {
        if (dialogueIndex > 0)
        {
            dialogueIndex--;
            UpdateDialogue();
        }
    }
}
