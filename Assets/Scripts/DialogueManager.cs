using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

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
        "Raj:Looks like I received a new email.",
        "Raj:Waaahhh!!! Finally my Scholarship is approved!",
        "Raj:Hmmmm... This is really strange.",
        "Raj:I should ask my friend about it."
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
    // Go to the previous dialogue/frame when W is pressed
    if (Input.GetKeyDown(KeyCode.W))
    {
        if (dialogueIndex > 0)
        {
            dialogueIndex--;

            // Restore the appropriate dialogue and character state
            switch (dialogueIndex)
            {
                case 0:
                    dialogueText.text = dialogues[0];

                    normalCharacter.SetActive(true);
                    happyCharacter.SetActive(false);
                    thinkingCharacter.SetActive(false);
                    break;

                case 1:
                    dialogueText.text = dialogues[1];

                    normalCharacter.SetActive(true);
                    happyCharacter.SetActive(false);
                    thinkingCharacter.SetActive(false);
                    isMoving = false;
                    break;

                case 2:
                    dialogueText.text = dialogues[2];

                    normalCharacter.SetActive(false);
                    happyCharacter.SetActive(true);
                    thinkingCharacter.SetActive(false);

                    if (emailPanel != null)
                        emailPanel.SetActive(emailOpened);
                    break;

                case 3:
                    dialogueText.text = dialogues[3];

                    normalCharacter.SetActive(false);
                    happyCharacter.SetActive(false);
                    thinkingCharacter.SetActive(true);
                    break;

                case 4:
                    dialogueText.text = dialogues[4];
                    break;
            }
        }

        return;
    }

    // Go to the next dialogue/frame when E is pressed
    if (Input.GetKeyDown(KeyCode.E))
    {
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
}