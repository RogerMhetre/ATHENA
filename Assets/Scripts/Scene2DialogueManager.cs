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
        "Rohan: Hey bro! Sorry I'm late.",
        "Raj :Ahh its okayyy!! Tell me did ur scholarship got approved?",
        "Rohan:   Scholaarshipppp?? Umm Nahhh broo It takes alot of time to get approved.",
        "Raj :  Heinnnnn??? Mine just got approved in the morning.",
        "Rohan: You must be lucky thennn… Now give me party in the Cantenn.",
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
    // Dialogue 1 & 2
    if (dialogueIndex < 1)
    {
        mainNormal.SetActive(true);
        return;
    }

    // Dialogue 3
    if (dialogueIndex == 1)
    {
        mainNormal.SetActive(true);
        friendNormal.SetActive(true);
        return;
    }

    // Dialogue 4 onwards
    if (dialogueIndex >1 && dialogueIndex <=6 ){
        mainTalking.SetActive(true);
        friendTalking.SetActive(true);
    }

    if(dialogueIndex == 7 ){teacher.SetActive(true);}
}

    void Update()
{
    // Previous dialogue/frame
    if (Input.GetKeyDown(KeyCode.W))
    {
        if (dialogueIndex > 0)
        {
            dialogueIndex--;
            UpdateDialogue();
        }

        return;
    }

    // Next dialogue/frame
    if (Input.GetKeyDown(KeyCode.E))
    {
        dialogueIndex++;

        if (dialogueIndex < dialogues.Length)
        {
            UpdateDialogue();
        }
        else
        {
            sceneTransition.LoadNextScene("Scene_03_Bedroom");
        }
    }
}
}