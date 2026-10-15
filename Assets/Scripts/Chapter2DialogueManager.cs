using TMPro;
using UnityEngine;

public class Chapter2DialogueManager : MonoBehaviour
{
    public GameObject normalCharacter;
    public GameObject happyCharacter;
    public GameObject thinkingCharacter;

    public TextMeshProUGUI dialogueText;

    public SceneTransition sceneTransition;

    private int dialogueIndex = 0;

    string[] dialogues =
    {
        "Ahh... It was a great sleep. Yesterday I learnt about the CIA Triad.",
        "That mysterious figure ATHENA was really interesting.",
        "I wish to see her again and learn new things.",
        "Yesterday was really interesting. I wonder what I will learn today.",
        "Now I should pack my bags and go to college."
    };

    void Start()
    {
        dialogueText.text = dialogues[0];

        normalCharacter.SetActive(true);
        happyCharacter.SetActive(false);
        thinkingCharacter.SetActive(false);
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.E))
        {
            dialogueIndex++;

            if (dialogueIndex < dialogues.Length)
            {
                dialogueText.text = dialogues[dialogueIndex];

                UpdateCharacter();
            }
            else
            {
                sceneTransition.LoadNextScene("Scene_02_Classroom");
            }
        }
    }

    void UpdateCharacter()
    {
        normalCharacter.SetActive(false);
        happyCharacter.SetActive(false);
        thinkingCharacter.SetActive(false);

        if (dialogueIndex == 0)
        {
            normalCharacter.SetActive(true);
        }
        else if (dialogueIndex == 1)
        {
            happyCharacter.SetActive(true);
        }
        else if (dialogueIndex == 2)
        {
            thinkingCharacter.SetActive(true);
        }
        else if (dialogueIndex == 3)
        {
            thinkingCharacter.SetActive(true);
        }
        else if (dialogueIndex == 4)
        {
            normalCharacter.SetActive(true);
        }
    }
}