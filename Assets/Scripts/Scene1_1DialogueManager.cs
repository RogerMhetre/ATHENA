using TMPro;
using UnityEngine;

public class Scene4DialogueManager : MonoBehaviour
{
    public TextMeshProUGUI dialogueText;

    public GameObject mainScared;
    public GameObject mainNormal;
    public GameObject mainTalking;
    public GameObject mainStopAthena;

    public GameObject athenaAppeared;
    public GameObject athenaNormal;
    public GameObject athenaTalking;

    public GameObject ciaImage;

    private int dialogueIndex = 0;

    string[] dialogues =
    {
        "User : Whh–whhhooo areee youuu??",

        "Athena : Don't be scared.. I am ATHENA... I am your Virtual Assistant... Your digital environment has suffered multiple security incidents.",

        "User : Ohhh!!! Can u tell me who hacked me????",

        "Athena : Negative... Now let's understand what you have lost.",

        "User : L-L-LLLL-Losttt???",

        "Athena : Yes... Now answer me three questions?\n1. What information was exposed?\n2. What information was modified?\n3. What service became unavailable?",

        "User : Ahhh… My Project Reports were exposed…My assignment files were deleted and modified and then I was unavailable to access my college’s website.",

        "Athena : In cybersecurity, every incident affects something important. Security is based on three fundamental principles C I A.",

        "CONFIDENTIALITY  INTEGRITY  AVAILABILITY",

        "User : Woahhh!!! Yess I understood means in short?",

        "Athena : Confidentiality protects information from unauthorized access.\nIntegrity ensures information remains accurate and unchanged.\nAvailability ensures systems and services remain accessible.",

        "User : Woahhh!!! Yess I understood means in short",

        "Athena : Confidentiality protects secrets.\nIntegrity protects accuracy.\nAvailability ensures access.",

        "User : Thank youuu",

        "Athena : Your project report was leaked = CONFIDENTIALITY violated.\nYour assignment was modified = INTEGRITY violated.\nCollege website unavailable = AVAILABILITY violated.",

        "User : Baapreyy !! I got itt nowww Thanks Athenaaa\nUhh Wai—-...."
    };

    void Start()
    {
        UpdateDialogue();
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
            Debug.Log("Scene Finished");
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

    void UpdateDialogue()
    {
        dialogueText.text = dialogues[dialogueIndex];

        // Disable everything first
        mainScared.SetActive(false);
        mainNormal.SetActive(false);
        mainTalking.SetActive(false);
        mainStopAthena.SetActive(false);

        athenaAppeared.SetActive(false);
        athenaNormal.SetActive(false);
        athenaTalking.SetActive(false);

        ciaImage.SetActive(false);

        switch (dialogueIndex)
        {
            // Dialogue 1
            case 0:
                mainScared.SetActive(true);
                athenaAppeared.SetActive(true);
                break;

            // Dialogue 2
            case 1:
                mainNormal.SetActive(true);
                athenaTalking.SetActive(true);
                break;

            // Dialogue 3
            case 2:
                mainTalking.SetActive(true);
                athenaNormal.SetActive(true);
                break;

            // Dialogue 4
            case 3:
                mainNormal.SetActive(true);
                athenaTalking.SetActive(true);
                break;

            // Dialogue 5
            case 4:
                mainTalking.SetActive(true);
                athenaNormal.SetActive(true);
                break;

            // Dialogue 6
            case 5:
                mainNormal.SetActive(true);
                athenaTalking.SetActive(true);
                break;

            // Dialogue 7
            case 6:
                mainTalking.SetActive(true);
                athenaNormal.SetActive(true);
                break;

            // Dialogue 8
            case 7:
                mainNormal.SetActive(true);
                athenaTalking.SetActive(true);
                break;

            // Dialogue 9
            case 8:
                ciaImage.SetActive(true);
                break;

            // Dialogue 10
            case 9:
                mainTalking.SetActive(true);
                athenaNormal.SetActive(true);
                break;

            // Dialogue 11
            case 10:
                mainNormal.SetActive(true);
                athenaTalking.SetActive(true);
                break;

            // Dialogue 12
            case 11:
                mainTalking.SetActive(true);
                athenaNormal.SetActive(true);
                break;

            // Dialogue 13
            case 12:
                mainNormal.SetActive(true);
                athenaTalking.SetActive(true);
                break;

            // Dialogue 14
            case 13:
                mainTalking.SetActive(true);
                athenaNormal.SetActive(true);
                break;

            // Dialogue 15
            case 14:
                mainNormal.SetActive(true);
                athenaTalking.SetActive(true);
                break;

            // Dialogue 16
            case 15:
                mainStopAthena.SetActive(true);
                break;
        }
    }
}
