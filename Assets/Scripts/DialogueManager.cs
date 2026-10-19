using TMPro;
using UnityEngine;

public class DialogueManager : MonoBehaviour
{
    public Transform player;
    public Transform laptopPoint;

    public GameObject emailPanel;

    public GameObject normalCharacter;
    public GameObject happyCharacter;
    public GameObject thinkingCharacter;

    public TextMeshProUGUI dialogueText;

    public SceneTransition sceneTransition;

    private bool isMoving = false;
    private bool emailOpened = false;
    private int dialogueIndex = 0;

    string[] dialogues =
    {
        "Another day...\nRaj: Let's check my emails before college.",
        "Looks like I received a new email.",
        "Waaahhh!!! Finally my Scholarship is approved!",
        "Hmmmm... This is really strange.",
        "I should ask my friend about it."
    };

    void Start()
    {
        dialogueText.text = dialogues[0];

        if (emailPanel != null)
            emailPanel.SetActive(false);

        emailOpened = false;

        normalCharacter.SetActive(true);
        happyCharacter.SetActive(false);
        thinkingCharacter.SetActive(false);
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

        // PLAYER MOVEMENT TOWARDS LAPTOP
        if (isMoving)
        {
            Vector3 targetPos = new Vector3(
                laptopPoint.position.x,
                laptopPoint.position.y,
                player.position.z
            );

            player.position = Vector3.MoveTowards(
                player.position,
                targetPos,
                3f * Time.deltaTime
            );

            if (Vector3.Distance(player.position, targetPos) < 0.1f)
            {
                isMoving = false;

                if (emailPanel != null)
                    emailPanel.SetActive(true);

                emailOpened = true;
            }
        }
    }

    void NextDialogue()
    {
        if (isMoving)
            return;

        if (dialogueIndex == 0)
        {
            dialogueIndex = 1;
            dialogueText.text = dialogues[1];
        }
        else if (dialogueIndex == 1)
        {
            isMoving = true;
            dialogueIndex = 2;
        }
        else if (emailOpened && dialogueIndex == 2)
        {
            if (emailPanel != null)
                emailPanel.SetActive(false);

            normalCharacter.SetActive(false);
            happyCharacter.SetActive(true);
            thinkingCharacter.SetActive(false);

            dialogueText.text = dialogues[2];
            dialogueIndex = 3;
        }
        else if (dialogueIndex == 3)
        {
            normalCharacter.SetActive(false);
            happyCharacter.SetActive(false);
            thinkingCharacter.SetActive(true);

            dialogueText.text = dialogues[3];
            dialogueIndex = 4;
        }
        else if (dialogueIndex == 4)
        {
            dialogueText.text = dialogues[4];
            dialogueIndex = 5;
        }
        else if (dialogueIndex == 5)
        {
            sceneTransition.LoadNextScene("Scene_02_Classroom");
        }
    }

    void PreviousDialogue()
    {
        if (isMoving)
            return;

        if (dialogueIndex == 5)
        {
            dialogueIndex = 4;
            dialogueText.text = dialogues[4];

            normalCharacter.SetActive(false);
            happyCharacter.SetActive(false);
            thinkingCharacter.SetActive(true);
        }
        else if (dialogueIndex == 4)
        {
            dialogueIndex = 3;
            dialogueText.text = dialogues[3];

            normalCharacter.SetActive(false);
            happyCharacter.SetActive(true);
            thinkingCharacter.SetActive(false);
        }
        else if (dialogueIndex == 3)
        {
            dialogueIndex = 2;
            dialogueText.text = dialogues[1];

            normalCharacter.SetActive(true);
            happyCharacter.SetActive(false);
            thinkingCharacter.SetActive(false);

            if (emailPanel != null)
                emailPanel.SetActive(true);
        }
        else if (dialogueIndex == 2)
        {
            dialogueIndex = 1;
            dialogueText.text = dialogues[1];

            if (emailPanel != null)
                emailPanel.SetActive(false);

            emailOpened = false;
        }
        else if (dialogueIndex == 1)
        {
            dialogueIndex = 0;
            dialogueText.text = dialogues[0];

            normalCharacter.SetActive(true);
            happyCharacter.SetActive(false);
            thinkingCharacter.SetActive(false);
        }
    }
}